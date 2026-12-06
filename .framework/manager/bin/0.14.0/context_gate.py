"""Mandatory Context gate source helper (read-only).

Profile admission and fresh snapshots are separate from raw managed-state
inspection/recovery. Context-required operator mutations use shared coordination and exact approved
plans. This source candidate is not a release or actual installation approval.
"""
LEGACY_VERSIONS = {"0.2.0", "0.2.1", "0.2.2"}  # retained historical reader
PROFILE = {"contractId":"core.project-context", "contractVersion":"0.1.0",
           "schemaVersion":"0.1.0", "bundleManifest":"context/bundle.json"}
REQUIRED_VERSIONS = {"0.3.0", "0.3.1"}


def profile(engine, descriptor):
    """Exact supported capability, including rejection of stripped descriptors."""
    version=descriptor["version"]
    if version in LEGACY_VERSIONS:
        engine.require("projectContext" not in descriptor,
                       "PC-E03: Unexpected legacy Context capability")
        return "legacy"
    engine.require(version in REQUIRED_VERSIONS and descriptor.get("projectContext")==PROFILE and
                   (descriptor.get("moduleActivation")=={'schemaVersion': '0.1.0', 'scope': 'workspace', 'config': '.workspace/config/framework.json', 'entryPoint': 'MODULE_ACTIVATION.md'} if version=="0.3.1" else "moduleActivation" not in descriptor),
                   "PC-E03: Unsupported Core capability profile")
    return "context-required-v1"


def required(engine, pkg, comps):
    """Evaluate effective Core for target operation, not only new Core installs."""
    version=pkg["version"] if pkg["id"]=="core" else comps.get("core",{}).get("version")
    return version in REQUIRED_VERSIONS or comps.get("core",{}).get("version") in REQUIRED_VERSIONS


def snapshot(engine,v,ops,trust_api,project,core_entry,trust):
    """Fresh gate from an actual, independently admitted effective Core identity.

    Callers must additionally verify installed/source payload bytes through
    the existing package/state engine, and hold operation coordination when
    doing mutations. This helper cannot grant authority or declare task readiness.
    """
    engine.require(core_entry["version"] in REQUIRED_VERSIONS and bool(trust)
                   and "release" in core_entry,
                   "PC-E03: Context-required Core needs trusted portable identity")
    admitted=engine.trusted_entry("core",core_entry,trust)
    identity=ops.root_id(v,project)
    structural=ops.validate_local_minimum(v,project)
    checked=trust_api.verify_context(engine,structural,trust,
                                    admitted["version"],admitted["release"]["registrySha256"])
    engine.require(checked["targetCoreRelease"]==admitted["release"] and
                   ops.root_id(v,project)==identity,
                   "PC-E07: Effective Core or Project identity changed")
    return {"profile":"context-required-v1","rootIdentity":identity,
            "projectId":checked["projectId"],"contract":checked["contract"],
            "bundleSha256":checked["bundleSha256"],
            "validatorSha256":checked["validatorSha256"],
            "requiredFiles":checked["requiredFiles"],
            "targetCoreRelease":checked["targetCoreRelease"]}


def recheck(engine,v,ops,trust_api,project,entry,trust,approved):
    observed=snapshot(engine,v,ops,trust_api,project,entry,trust)
    engine.require(observed==approved,"PC-E07: Approved Context snapshot changed")
    return observed
