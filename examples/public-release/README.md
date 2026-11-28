# nudisco ai — a public release walkthrough

Use this example with the [static-release skill](../../skills/nudisco-ai-static-release/SKILL.md). It demonstrates the current **der-specific** packer; it is not a generic packager for arbitrary projects. Run it deliberately from the repository root with Python 3.10 or newer. It makes no network calls or publication changes.

## Check and package the actual source

```bash
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/package_release.py pack ../nudisco-ai-der-v0.5.0.zip
python3 tools/package_release.py verify ../nudisco-ai-der-v0.5.0.zip
```

Use a new output filename if that archive already exists. The packer deliberately refuses to overwrite it. The output must be outside the source directory.

The ZIP contains the reviewed source under `nudisco-ai-der/`, plus `RELEASE-MANIFEST.json` and `SHA256SUMS.txt` at its root. The ledger describes exact archive member bytes. Verification reads the archive without extracting or executing it. The supplied tests separately exercise an extracted release generated from trusted local test source.

## See an unexpected file rejected

The following exercise copies only the explicit reviewed paths into a temporary directory. It adds a fictional note, confirms that packaging refuses it, then removes that temporary fixture and verifies a clean package. The original source is unchanged and all temporary files are removed when the exercise ends.

```bash
python3 - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
from tools.package_release import pack, verify
from tools.public_files import PUBLIC_FILES
from tools.validate import validate

source = Path.cwd()
validate(source)
with TemporaryDirectory(prefix='nudisco-ai-release-example-') as temporary:
    area = Path(temporary)
    fixture = area / 'source'
    for name in PUBLIC_FILES:
        target = fixture / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((source / name).read_bytes())

    note = fixture / 'DO-NOT-PUBLISH.fixture.txt'
    note.write_text('Fictional unreviewed note. No private content.\n')
    blocked = area / 'blocked.zip'
    try:
        pack(blocked, fixture)
    except ValueError as error:
        assert 'Unreviewed public file: DO-NOT-PUBLISH.fixture.txt' in str(error)
        assert not blocked.exists()
        print('Expected: unreviewed file rejected; no archive created.')
    else:
        raise AssertionError('The unreviewed file was not rejected.')

    note.unlink()
    output = area / 'reviewed.zip'
    pack(output, fixture)
    result = verify(output)
    assert result['public_files'] == len(PUBLIC_FILES)
    print('Verified reviewed files:', result['public_files'])
    print('Package version:', result['version'])
PY
```

## Read the result accurately

The rejection establishes that an extra path cannot quietly join the reviewed package. It does not decide whether an already allowed file contains private prose. That requires content review.

The successful verification establishes the archive's reviewed boundary, file sizes and internal hashes. A checksum does not establish authorship, native client compatibility, a deployed website or an independent catalogue listing. Those have separate evidence requirements.

Do not copy owner handoffs or production exports into this exercise. A short fictional note is enough to demonstrate the boundary.

Author: **nudisco ai**. This original walkthrough follows the repository's license.
