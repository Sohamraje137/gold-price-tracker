import sys; sys.path.insert(0,"src")
from gold_tracker.fetch import parse_fred_csv, parse_stooq_csv
from gold_tracker.store import merge, write
from gold_tracker.signals import changes, regimes, priced_in
def test_parse_missing():
    assert parse_fred_csv("observation_date,T10YIE\n2026-01-01,2.3\n2026-01-02,.\n","T10YIE")=={"2026-01-01":2.3}
    assert parse_stooq_csv("Date,Close\n2026-01-01,2600.5\n")=={"2026-01-01":2600.5}
def test_merge_spread_dedupe(tmp_path=None):
    import tempfile
    s={"DGS10":{"2026-01-01":4.5},"DGS2":{"2026-01-01":4.0},"T10YIE":{"2026-01-01":2.3},"DFII10":{"2026-01-01":2.0}}
    rows=merge(s); assert rows[0]["spread_2s10s"]==0.5
    with tempfile.TemporaryDirectory() as d:
        write(rows,d); write(rows,d)
        assert open(f"{d}/macro_tracker.csv").read().count("2026-01-01")==1
def test_signals():
    rows=[]
    for i in range(70):
        rows.append({"date":f"2026-01-{(i%28)+1:02d}-{i}","T10YIE":str(2.0+i*0.01),"DFII10":str(2.0-i*0.01),"DGS10":"4.5","DGS2":"4.0","spread_2s10s":"0.5","T5YIE":"2.1","gold":"","dxy":""})
    sig=changes(rows); assert sig["T10YIE"]["chg_20d"]==0.2
    assert any("outpacing" in f for f in regimes(sig)); assert "not fully" in priced_in(sig)
