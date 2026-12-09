"""V8 adds one Manager to the exact V7 distribution, retaining all identities."""
verify_v7 = verify
V8_BASE_COMMIT = "750ca9a9ff49124fe1a8dbf0d143eee15e95ba9d"
V8_BASE_REGISTRY = "0c42c12dc0736afaadd6a66808549526b79c195b170838ad058c3addee7d3bcc"
V8_BASE_CATALOG = "26bd77fc585cbbefb995ecf863914976e9a6b61b66193fddda17424ce4c57e7c"


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v8":
        return verify_v7(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(anchor == V8_BASE_REGISTRY and catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": V8_BASE_COMMIT,
                "registrySha256": V8_BASE_REGISTRY, "catalogSha256": V8_BASE_CATALOG},
            "V8 predecessor or registry differs")
    old, payloads, _ = verify_v7(repo, V8_BASE_COMMIT, V8_BASE_REGISTRY, V8_BASE_CATALOG)
    expected = blobs(repo, inventory(repo, V8_BASE_COMMIT, bare=True), bare=True)
    expected["history/v7/distribution.json"] = expected.pop(CATALOG_NAME)
    require(catalog["historicalRegistrySha256"] == old["historicalRegistrySha256"] and
            catalog["retainedManagers"] == [old["manager"], *old["retainedManagers"]],
            "Historical inventory differs")
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.16.0", "Unsupported V8 Manager")
    commit_value(ref["sourceCommit"])
    prefix = "components/manager/0.16.0/"
    raw = allfiles[prefix+"release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    manifest = parse(raw)
    exact(manifest, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(manifest["schema"] == "git-manager-release-v1" and
            all(manifest[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager identity differs")
    names_ok(list(manifest["files"]))
    payload = {n: allfiles[prefix+"payload/"+n] for n in manifest["files"]}
    require(file_map(payload) == manifest["files"] and
            sha(canonical(manifest["files"])) == ref["payloadDigest"], "Manager payload differs")
    desc = parse(payload["manager.json"])
    require(desc["id"] == "manager" and desc["version"] == "0.16.0" and
            desc["helper"] == "mfm_operator.py" and set(desc["payload"]) == set(payload) and
            len(desc["payload"]) == len(payload) and
            {"ins_operator.py", "install_session.py", "clone_session.py",
             "manager_upgrade.py", "manager_upgrade_contract.py", "git_state.py", "setup_backup.py",
             "platform_profile.py", "safe_git_state.py", "filter_admission.py", "lfs_evidence.py",
             "adoption_review.py", "windows_backup.py"} <= set(payload),
            "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    expected[prefix+"release.json"] = raw
    expected.update({prefix+"payload/"+n:b for n,b in payload.items()})
    require(allfiles == expected, "Unexpected or changed V8 distribution entries")
    return catalog, {**payloads, ("manager", "0.16.0"):payload}, len(allfiles)


if __name__ == "__main__":
    main_v4()
