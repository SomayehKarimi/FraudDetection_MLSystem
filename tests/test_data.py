from fraud_system.data.load_data import load_raw_data

def test_load_data():
    df = load_raw_data("data/raw/creditcard.csv")
    assert not df.empty