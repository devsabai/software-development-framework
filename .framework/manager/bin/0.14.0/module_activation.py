"""DEC-071 source candidate; not part of Core 0.3.0 release.

Pure policy functions. The caller must verify installed releases, Project
Context, recovery and authority before acting. No filesystem or tool access.
"""
import json
import re

ID = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*\Z")
RESERVED = {"core", "manager", "document-publishing"}
MAX_BYTES = 65536


class ActivationError(ValueError):
    pass


def require(ok, reason):
    if not ok:
        raise ActivationError(reason)


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate JSON key: " + key)
        result[key] = value
    return result


def _constant(value):
    raise ActivationError("Invalid JSON constant: " + value)


def parse(raw):
    require(isinstance(raw, bytes) and len(raw) <= MAX_BYTES,
            "Activation configuration must be bounded UTF-8 bytes")
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs,
                          parse_constant=_constant)
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise ActivationError("Invalid activation JSON: " + str(exc)) from exc


def domain_ids(values):
    require(isinstance(values, (list, tuple)), "Expected list of Domain IDs")
    require(all(isinstance(x, str) and ID.fullmatch(x) and x not in RESERVED
                for x in values), "Invalid or non-Domain ID")
    require(len(set(values)) == len(values), "Duplicate Domain ID")
    return frozenset(values)


def validate(value, installed):
    available = domain_ids(installed)
    require(isinstance(value, dict) and set(value) == {
        "schemaVersion", "profile", "enabledModules"}, "Unsupported activation fields")
    require(value["schemaVersion"] == "0.1.0", "Unsupported activation schema")
    profile = value["profile"]
    require(isinstance(profile, str) and ID.fullmatch(profile), "Invalid profile ID")
    require(isinstance(value["enabledModules"], list), "Expected explicit activation list")
    enabled = domain_ids(value["enabledModules"])
    require(enabled <= available, "Unknown or no longer installed Domain; reconcile setup")
    return enabled


def evaluate(raw, installed):
    """No implicit default or auto-enable; invalid config is diagnostic, not a reset."""
    available = domain_ids(installed)
    if raw is None:
        return {"state": "setup-required", "enabled": [], "disabled": sorted(available)}
    try:
        enabled = validate(parse(raw), installed)
    except ActivationError as exc:
        return {"state": "invalid", "enabled": [], "disabled": sorted(available),
                "reason": str(exc)}
    return {"state": "configured", "enabled": sorted(enabled),
            "disabled": sorted(available - enabled)}


def candidate(installed, selected, profile="custom"):
    """Build explicit personal selection; does not persist or grant authority."""
    enabled = domain_ids(selected)
    value = {"schemaVersion": "0.1.0", "profile": profile,
             "enabledModules": sorted(enabled)}
    validate(value, installed)
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode("utf-8")


def session_selection(raw, installed, requested, *, trusted_ready, authorized):
    """Fail closed; select only needed enabled domains. No cross-domain invocation."""
    require(trusted_ready is True, "Trusted Project readiness required")
    require(authorized is True, "Human-authorized work scope required")
    state = evaluate(raw, installed)
    require(state["state"] == "configured", "Personal activation setup required")
    selection = domain_ids(requested)
    require(selection <= frozenset(state["enabled"]), "Requested Domain not enabled")
    return sorted(selection)
