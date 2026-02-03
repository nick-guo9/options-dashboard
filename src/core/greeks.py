import numpy as np
from scipy.stats import norm


def calculate_greeks(S, K, T, r, sigma, option_type):
    """
    Calculates Greeks for Call or Put.
    option_type: "CALL" or "PUT"
    """
    if T <= 0 or sigma <= 0:
        return {"delta": 0, "gamma": 0, "vega": 0, "theta": 0}

    # 1. d1 and d2
    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    pdf_d1 = norm.pdf(d1)
    cdf_d1 = norm.cdf(d1)
    cdf_d2 = norm.cdf(d2)

    # 2. Greeks Calculation
    gamma = pdf_d1 / (S * sigma * np.sqrt(T))
    vega = (S * pdf_d1 * np.sqrt(T)) / 100  # Divide by 100 for 1% change

    if option_type == "CALL":
        delta = cdf_d1
        theta_annual = -(S * pdf_d1 * sigma) / (2 * np.sqrt(T)) - r * K * np.exp(-r * T) * cdf_d2

    elif option_type == "PUT":
        delta = cdf_d1 - 1
        theta_annual = -(S * pdf_d1 * sigma) / (2 * np.sqrt(T)) + r * K * np.exp(-r * T) * norm.cdf(-d2)
    else:
        # Fallback for error safety
        delta, theta_annual = 0, 0

    theta = theta_annual / 365  # Divide by 365 for daily decay

    return {
        "delta": delta,
        "gamma": gamma,
        "vega": vega,
        "theta": theta
    }
