from ioc_platform.cli import load_iocs, render_markdown


def test_load_iocs_deduplicates_and_skips_non_public(tmp_path):
    f = tmp_path / "iocs.txt"
    f.write_text("8.8.8.8\n8.8.8.8\n127.0.0.1\ninvalid\n", encoding="utf-8")
    assert load_iocs(f) == ["8.8.8.8"]


def test_markdown_output():
    result = render_markdown([{"ip": "8.8.8.8", "country": "United States", "threat_score": 20}])
    assert "| 8.8.8.8 | United States | 20 |" in result
