"""MUP source candidate: exact Manager-only release transition validation.

No target mutation here. All release payloads must first be independently
authenticated by the versioned distribution verifier.
"""
from hashlib import sha256

SOURCE_VERSIONS = ("0.12.1", "0.13.0", "0.14.0", "0.15.0")
TARGET_VERSION = "0.16.0"
SOURCE_PINS = {
    "0.12.1": {
        "distributionCommit": "388c18644a4da94bd70c3051ac4e5f8b258d522f",
        "catalogSha256": "9bb5fd30f02428e50187cc5c6320b6b2b11ac308795ac34ac44104dd668b0f9e",
        "sourceCommit": "67b0b62676b834f442d8db34f1fee614b55a0ff1",
        "manifestSha256": "b6fb5ad36f22b0ed6beaf505d24ab54bd3f325c0476360839e9b650f1d0e3803",
        "payloadDigest": "95eb38129b8418dd42acb7f4f21c486259d35590ce5e21da30c6842aba811e41",
        "verifierSha256": "aede1b58dac9b6557d10bf508e0bb80ff5a085682265aabca193669924ec6afb",
    },
    "0.13.0": {
        "distributionCommit": "11cc07adba3eb5f9c66c698a24c0ef0e87c17ba2",
        "catalogSha256": "eb442fd89fafa81aaac9c23cca196a81f715e908f6892b784ad367067d7bde3d",
        "sourceCommit": "189827e36f39269a1fdcec6e957bae817a708b5c",
        "manifestSha256": "80ba64d438d2c307bf4a6a7219ffc94bd57858a75693f1cc92e7c898cac1a225",
        "payloadDigest": "4030cc98e03118981f3e8272cae7dd91fc85ef3c58dc57feab7fa3e45b6c16b8",
        "verifierSha256": "b893517b135ddd36bbc3328c02bdd5808edb7a0c18c2caf6e63d3885ebad3cd4",
    },
    "0.14.0": {'catalogSha256': '99637259998cf7f30e37fdb94c4c06abf7f4f776826fd14a1cc4718844414ede', 'distributionCommit': 'fb4a20b4546fce76c0308a20a076749e772a2d92', 'manifestSha256': 'cb122724eea30b31881fbdd5eec26de841eb3cbb38f5cfe4288329ede41c12fa', 'payloadDigest': '978fc5fae5181e97ce55168890be4d1167735f68513abf3255a2659014fa834f', 'sourceCommit': 'a128fcbbf061026e51b4e39055fcae7146cc20af', 'verifierSha256': 'ca46194d2059cffb91345bd5dbe2ca64167581e26b8bf26504e71922dbfbcab6'},
    "0.15.0": {'catalogSha256': '26bd77fc585cbbefb995ecf863914976e9a6b61b66193fddda17424ce4c57e7c', 'distributionCommit': '750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d', 'manifestSha256': '4c1ca7a3910677ba34f9684b37afe559a2afbc96b4faf120cb32e4037ebfaad7', 'payloadDigest': '9521971555ff691ed039f181f54b5550583a4e3740cf0f18dc2a72300d0f80d0', 'sourceCommit': '439fb07af561e3e4c2a128285c08a68201a8c4a1', 'verifierSha256': '8b3f1445f33ff58ba94b7ad5c761c126c425fadacce337c5b8e7b2c91c86eeb4'},
}
REGISTRY = "0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
HISTORICAL = [
    "07c4528ef47b6e0e723de91e688181fd70763b3b90a4f333dad596b1e3691dd0",
    "1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94",
    "27596f71bd948991d8065dbd830afd5d155dfcc62159c16493961f616fd99c51",
    "e25b48ee164b823f6f7d31f74c30b53dc8603a84d0d6c6535b5cac46c071d624",
]
TRUST_KEYS = set(next(iter(SOURCE_PINS.values()))) | {
    "version", "registrySha256", "historicalRegistrySha256"
}
COMPONENTS = {"core": "0.3.1", "project-management": "0.1.3",
              "requirement-engineering": "0.1.3", "document-publishing": "0.12.0"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def source_pin(trust):
    """Admit only the reviewed V4/V5 release pins, not any matching SemVer."""
    require(isinstance(trust, dict) and set(trust) == TRUST_KEYS,
            "Unexpected source trust profile")
    version = trust["version"]
    require(isinstance(version, str) and version in SOURCE_PINS,
            "Unsupported Manager upgrade source")
    require(all(trust[k] == v for k, v in SOURCE_PINS[version].items()),
            "Exact source release pin differs")
    require(trust["registrySha256"] == REGISTRY and
            isinstance(trust["historicalRegistrySha256"], list) and
            sorted(trust["historicalRegistrySha256"]) == sorted(HISTORICAL),
            "Source registry anchors differ")
    return version


def payload_digest(payload):
    """Useful for diagnostics only; release manifests remain authoritative."""
    return {name: sha256(raw).hexdigest() for name, raw in sorted(payload.items())}


def validate_transition(source_trust, target_trust, source_payloads, target_payloads):
    """Compare actual verified byte maps, not only their version strings."""
    version = source_pin(source_trust)
    require(isinstance(target_trust, dict) and set(target_trust) == TRUST_KEYS and
            target_trust["version"] == TARGET_VERSION, "Unsupported Manager upgrade target")
    require(target_trust["registrySha256"] == REGISTRY and
            isinstance(target_trust["historicalRegistrySha256"], list) and
            sorted(target_trust["historicalRegistrySha256"]) == sorted(HISTORICAL),
            "Target registry anchors differ")
    require(all(isinstance(target_trust[k], str) and
                len(target_trust[k]) == (40 if k.endswith("Commit") else 64) and
                all(c in "0123456789abcdef" for c in target_trust[k])
                for k in SOURCE_PINS[version]), "Invalid target release pin")
    require(("manager", version) in source_payloads, "Source Manager missing")
    require(set(target_payloads) >= set(source_payloads) | {("manager", TARGET_VERSION)},
            "Missing retained release identity")
    require(all(target_payloads[k] == value for k, value in source_payloads.items()),
            "Historical release payload changed")
    require(all((cid, ver) in source_payloads for cid, ver in COMPONENTS.items()),
            "Expected component identity absent")
    require(all(key in target_payloads for key in (("manager", v) for v in SOURCE_VERSIONS)),
            "All historical Manager identities must be retained")
    require(set(target_payloads) - set(source_payloads) <=
            {("manager", v) for v in (*SOURCE_VERSIONS, TARGET_VERSION)},
            "Unexpected new non-Manager release identity")
    return {"source": version, "target": TARGET_VERSION,
            "retainedIdentities": len(source_payloads),
            "preservedComponents": dict(COMPONENTS),
            "targetManagerFiles": len(target_payloads["manager", TARGET_VERSION])}
