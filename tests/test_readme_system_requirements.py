from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_readme_documents_self_host_system_requirements():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    assert "### System requirements" in readme
    assert "UI + cloud/API models" in readme
    assert "Docker self-host with bundled ChromaDB/SearXNG" in readme
    assert "Local Cookbook model serving" in readme
    assert "On a small VPS" in readme
