"""V4 extends the exact controlled DEC-071 V3 distribution with DEC-072 identities."""
verify_v3 = verify
V4_BASE_COMMIT = "e11ce044424d6eea8d373cb67d66b9caf6610b48"
V4_BASE_REGISTRY = "1aaf9090055ced59fc2cf36bef04e09f4c34054e83d72ea9f8d93f7396679e94"
V4_BASE_CATALOG = "4cb2901d4e1add0c79e984e1cd50d7670a3b2c143febf46e731043c82b58bac5"
V4_NEW_VERSIONS = {"document-publishing": "0.12.0"}


def verify(repo, commit, anchor, catalog_anchor):
    inspect_bare(repo)
    allfiles = blobs(repo, inventory(repo, commit, bare=True), bare=True)
    require(sha(allfiles[CATALOG_NAME]) == hash_value(catalog_anchor), "Catalogue anchor mismatch")
    catalog = parse(allfiles[CATALOG_NAME])
    if catalog.get("schema") != "git-distribution-v4":
        return verify_v3(repo, commit, anchor, catalog_anchor)
    exact(catalog, ("schema", "registrySha256", "manager", "historicalRegistrySha256",
                    "retainedManagers", "previousDistribution"))
    require(catalog["registrySha256"] == anchor and
            catalog["previousDistribution"] == {"commit": V4_BASE_COMMIT,
                "registrySha256": V4_BASE_REGISTRY, "catalogSha256": V4_BASE_CATALOG},
            "V4 historical distribution identity mismatch")
    old_catalog, old_payloads, _ = verify_v3(repo, V4_BASE_COMMIT, V4_BASE_REGISTRY, V4_BASE_CATALOG)
    old_files = blobs(repo, inventory(repo, V4_BASE_COMMIT, bare=True), bare=True)
    expected = {}
    for name, raw in old_files.items():
        if name == REGISTRY_NAME:
            name = "registries/" + V4_BASE_REGISTRY + "/registry.json"
        elif name == CATALOG_NAME:
            name = "history/v3/distribution.json"
        require(allfiles.get(name) == raw, "Historical distribution bytes changed: " + name)
        expected[name] = raw
    historical = sorted([V4_BASE_REGISTRY, *old_catalog["historicalRegistrySha256"]])
    require(catalog["historicalRegistrySha256"] == historical and
            catalog["retainedManagers"] == [old_catalog["manager"], *old_catalog["retainedManagers"]],
            "Historical inventory mismatch")
    old_rows = registry_rows(old_files[REGISTRY_NAME], V4_BASE_REGISTRY)
    rows = registry_rows(allfiles[REGISTRY_NAME], anchor)
    require(all(rows.get(k) == v for k, v in old_rows.items()) and
            set(rows) - set(old_rows) == set(V4_NEW_VERSIONS.items()),
            "Unexpected changed or new Component identity")
    expected[REGISTRY_NAME] = allfiles[REGISTRY_NAME]
    expected[CATALOG_NAME] = allfiles[CATALOG_NAME]
    payloads = dict(old_payloads)
    for cid, version in V4_NEW_VERSIONS.items():
        row = rows[cid, version]
        prefix = "components/" + cid + "/" + version + "/"
        manifest_path = prefix + "release.json"
        raw = allfiles[manifest_path]
        m = legacy_manifest(raw, row)
        require(set(m["lfPaths"]) == set(m["files"]), "New Component requires LF profile")
        payload = {n: allfiles[prefix + "payload/" + n] for n in m["files"]}
        require(file_map(payload) == m["files"], "New Component payload differs")
        desc = parse(payload["core.json" if cid == "core" else
                             "publishing.json" if cid == "document-publishing" else "module.json"])
        require(desc["id"] == cid and desc["version"] == version and
                set(desc["payload"]) == set(payload) and len(desc["payload"]) == len(payload),
                "New Component descriptor differs")
        expected[manifest_path] = raw
        expected.update({prefix + "payload/" + n: b for n, b in payload.items()})
        payloads[cid, version] = payload
    ref = catalog["manager"]
    exact(ref, ("id", "version", "sourceCommit", "manifestSha256", "payloadDigest"))
    require(ref["id"] == "manager" and ref["version"] == "0.12.1", "Unsupported V4 Manager")
    commit_value(ref["sourceCommit"])
    require(all(rows[cid, version]["commit"] == ref["sourceCommit"]
                for cid, version in V4_NEW_VERSIONS.items()), "Candidate source snapshot differs")
    prefix = "components/manager/0.12.1/"
    raw = allfiles[prefix + "release.json"]
    require(sha(raw) == hash_value(ref["manifestSha256"]), "Manager manifest differs")
    m = parse(raw)
    exact(m, ("schema", "id", "version", "sourceCommit", "payloadDigest", "files"))
    require(m["schema"] == "git-manager-release-v1" and
            all(m[k] == ref[k] for k in ("id", "version", "sourceCommit", "payloadDigest")),
            "Manager release identity mismatch")
    names_ok(list(m["files"]))
    payload = {n: allfiles[prefix + "payload/" + n] for n in m["files"]}
    require(file_map(payload) == m["files"] and sha(canonical(m["files"])) == ref["payloadDigest"],
            "Manager payload differs")
    d = parse(payload["manager.json"])
    require(d["id"] == "manager" and d["version"] == "0.12.1" and
            d["helper"] == "mfm_operator.py" and set(d["payload"]) == set(payload) and
            len(d["payload"]) == len(payload), "Manager descriptor differs")
    require(payload["context_validator.py"] == payloads["core", "0.3.1"]["context/validator.py"],
            "Core/Manager Context validator mismatch")
    expected[prefix + "release.json"] = raw
    expected.update({prefix + "payload/" + n: b for n, b in payload.items()})
    payloads["manager", "0.12.1"] = payload
    require(allfiles == expected, "Unexpected V4 distribution entries")
    return catalog, payloads, len(allfiles)


def main_v4():
    p = argparse.ArgumentParser(description="Verify exact V4/V3/V2 local Git distribution")
    for k in ("repository", "commit", "registry-sha256", "catalog-sha256"):
        p.add_argument("--" + k, required=True)
    a = p.parse_args()
    c, payloads, count = verify(absolute(a.repository), a.commit, a.registry_sha256, a.catalog_sha256)
    print(json.dumps({"result": "verified-git-distribution", "schema": c["schema"],
                      "files": count, "componentIdentities": len(payloads)}, indent=2))


if __name__ == "__main__":
    try:
        main_v4()
    except (DistributionError, OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print("Git distribution blocked: " + str(exc), file=sys.stderr)
        sys.exit(1)
