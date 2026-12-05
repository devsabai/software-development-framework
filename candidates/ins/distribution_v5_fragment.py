"""V5 adds only the INS Manager to the exact V4 distribution."""
verify_v4 = verify
V5_BASE_COMMIT = "388c18644a4da94bd70c3051ac4e5f8b258d522f"
V5_BASE_REGISTRY = "0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
V5_BASE_CATALOG = "9bb5fd30f02428e50187cc5c6320b6b2b11ac308795ac34ac44104dd668b0f9e"


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v5":
        return verify_v4(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(anchor == V5_BASE_REGISTRY and catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": V5_BASE_COMMIT,
                "registrySha256": V5_BASE_REGISTRY, "catalogSha256": V5_BASE_CATALOG},
            "V5 predecessor or unchanged registry differs")
    old, payloads, _ = verify_v4(repo, V5_BASE_COMMIT, V5_BASE_REGISTRY, V5_BASE_CATALOG)
    expected = blobs(repo, inventory(repo, V5_BASE_COMMIT, bare=True), bare=True)
    expected["history/v4/distribution.json"] = expected.pop(CATALOG_NAME)
    require(catalog["historicalRegistrySha256"] == old["historicalRegistrySha256"] and
            catalog["retainedManagers"] == [old["manager"], *old["retainedManagers"]],
            "Historical inventory differs")
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.13.0", "Unsupported V5 Manager")
    commit_value(ref["sourceCommit"])
    prefix = "components/manager/0.13.0/"
    raw = allfiles[prefix+"release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    m = parse(raw)
    exact(m, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(m["schema"] == "git-manager-release-v1" and
            all(m[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager identity differs")
    names_ok(list(m["files"]))
    payload = {n: allfiles[prefix+"payload/"+n] for n in m["files"]}
    require(file_map(payload) == m["files"] and sha(canonical(m["files"])) == ref["payloadDigest"],
            "Manager payload differs")
    d = parse(payload["manager.json"])
    require(d["id"] == "manager" and d["version"] == "0.13.0" and
            d["helper"] == "mfm_operator.py" and set(d["payload"]) == set(payload) and
            len(d["payload"]) == len(payload) and
            {"ins_operator.py", "install_session.py", "clone_session.py"} <= set(payload),
            "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    expected[prefix+"release.json"] = raw
    expected.update({prefix+"payload/"+n:b for n,b in payload.items()})
    require(allfiles == expected, "Unexpected or changed V5 distribution entries")
    return catalog, {**payloads, ("manager", "0.13.0"):payload}, len(allfiles)


if __name__ == "__main__":
    main_v4()
