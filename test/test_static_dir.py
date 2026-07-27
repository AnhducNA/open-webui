import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'backend'))

from open_webui.env import resolve_static_dir


def test_resolve_static_dir_prefers_workspace_static_when_favicon_exists(tmp_path):
    package_static_dir = tmp_path / 'backend' / 'open_webui' / 'static'
    package_static_dir.mkdir(parents=True)

    workspace_static_dir = tmp_path / 'static'
    workspace_static_dir.mkdir(parents=True)
    (workspace_static_dir / 'favicon.png').write_bytes(b'favicon')

    resolved_dir = resolve_static_dir(
        package_static_dir=package_static_dir,
        workspace_static_dir=workspace_static_dir,
    )

    assert resolved_dir == workspace_static_dir
