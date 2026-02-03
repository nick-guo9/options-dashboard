from dataclasses import dataclass
from datetime import date
from typing import List, Optional


class OptionType:
    CALL = "CALL"
    PUT = "PUT"


@dataclass
class OptionContract:
    symbol: str
    option_type: str
    strike: float
    expiry: date
    last_price: float
    bid: float
    ask: float

    # Optional fields (we fill these later)
    implied_volatility: Optional[float] = None
    delta: Optional[float] = None
    gamma: Optional[float] = None
    vega: Optional[float] = None
    theta: Optional[float] = None


@dataclass
class OptionChain:
    underlying_ticker: str
    expiry_date: date
    spot_price: float
    options: List[OptionContract]
