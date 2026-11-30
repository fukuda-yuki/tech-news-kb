from collector.cli import main
from tests.conftest import ROOT


def test_production_run_without_api_key_stops_before_fetching(monkeypatch, tmp_path, caplog):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    # 設定は本物を使い、出力先と state は一時フォルダにして何も書かれないことを確かめる
    (tmp_path / "config").mkdir()
    for name in ("feeds.yml", "taxonomy.yml"):
        (tmp_path / "config" / name).write_bytes((ROOT / "config" / name).read_bytes())

    assert main(["--root", str(tmp_path)]) == 2
    assert "ANTHROPIC_API_KEY" in caplog.text
    assert not (tmp_path / "content").exists()
    assert not (tmp_path / "state").exists()
