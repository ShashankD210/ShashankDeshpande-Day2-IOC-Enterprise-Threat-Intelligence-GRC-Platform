from typing import ClassVar

from ioc_platform.enrichment import EnrichmentError, OTXClient


class FakeResponse:
    status_code = 200
    headers: ClassVar[dict] = {}
    def raise_for_status(self): pass
    def json(self):
        return {"country_name": "Example", "pulse_info": {"count": 3}}


class FakeSession:
    def get(self, *args, **kwargs): return FakeResponse()


def test_otx_score_is_documented_heuristic():
    client = OTXClient(api_key="test", delay=0)
    result = client.enrich("8.8.8.8", session=FakeSession())
    assert result["country"] == "Example"
    assert result["threat_score"] == 30
    assert "heuristic" in result["score_method"]


def test_private_ip_rejected():
    client = OTXClient()
    try:
        client.enrich("127.0.0.1", session=FakeSession())
    except EnrichmentError as exc:
        assert "globally routable" in str(exc)
    else:
        raise AssertionError("private IP must be rejected")
