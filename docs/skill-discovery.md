# nudisco ai der — optional skill discovery staging

The [Agent Skills discovery proposal, version 0.2.0](https://github.com/cloudflare/agent-skills-discovery-rfc) describes a well-known index and content digests. This maintainer utility prepares that proposal's single-file profile for the nine standalone text skills by **nudisco ai**. It is experimental distribution material, not a new plugin or an active endpoint.

From the reviewed source root, choose a **new directory outside the repository**:

```sh
python3 tools/skill_index.py stage ../nudisco-ai-der-skill-stage
python3 tools/skill_index.py verify ../nudisco-ai-der-skill-stage
```

Every parent directory must exist and be free of symlinks. For example, `../build/../stage` requires a real `build` directory beside the repository. If it is absent or a symlink, staging stops before writing any files.

The directory contains `.well-known/agent-skills/index.json` and one `SKILL.md` per indexed skill. Descriptions are taken from the original frontmatter. Relative artifact URLs resolve beside the index, and each `sha256:` value represents the exact file bytes. Verification compares the staged file inventory, index and artifacts against the validated local source. No deployment is attempted, and existing output is refused. A hash checks bytes, not author trust or permission to execute instructions.

A host would need to serve the files at the proposed well-known path, preserve their bytes, provide suitable media types and support GET/HEAD. This utility does not configure hosting, alter a site or contact a discovery service. Hosting decisions remain separate owner-authorized work. A generated index is evidence of a prepared format only, not of client support or independent indexing. Do not submit, ping or manufacture discovery activity.
