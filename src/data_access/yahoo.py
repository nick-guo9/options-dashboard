import yfinance as yf
from datetime import date
from src.models.option import OptionContract, OptionType, OptionChain


def get_expiry_dates(ticker_symbol: str):
    """Returns a tuple of date strings (e.g. '2025-12-20')"""
    stock = yf.Ticker(ticker_symbol)
    return stock.options


def get_option_chain(ticker_symbol: str, expiry_date: date) -> OptionChain:
    """
    Fetches the Spot Price AND the Options, and packages them
    into a clean OptionChain object.
    """
    print(f"Fetching {ticker_symbol} chain for {expiry_date}...")

    stock = yf.Ticker(ticker_symbol)

    # 1. Get the Current Spot Price
    # We try 'fast_info' first, then fallback to 'history' if that fails
    try:
        spot_price = stock.fast_info['last_price']
    except BaseException:
        history = stock.history(period="1d")
        spot_price = history['Close'].iloc[-1]

    # 2. Get the Options Data
    yf_chain = stock.option_chain(expiry_date)
    calls_data = yf_chain.calls

    # 3. Convert Yahoo data into OUR clean objects
    my_options = []

    for index, row in calls_data.iterrows():
        contract = OptionContract(
            symbol=row['contractSymbol'],
            option_type=OptionType.CALL,
            strike=row['strike'],
            expiry=expiry_date,
            last_price=row['lastPrice'],
            bid=row['bid'], # These seem to be unreliable from Yahoo Finance
            ask=row['ask'],
        )
        my_options.append(contract)

    # 4. Return the "Box" (The OptionChain object)
    return OptionChain(
        underlying_ticker=ticker_symbol,
        expiry_date=expiry_date,
        spot_price=spot_price,
        options=my_options
    )
