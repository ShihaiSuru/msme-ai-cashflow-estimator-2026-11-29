#!/usr/bin/env python3
"""
MSME AI Cash Flow Estimator - Starter Script
===========================================
Practical working capital and cash flow forecaster for Indian MSMEs.

This starter version uses simple numeric inputs to demonstrate core logic:
- Net daily cash flow estimation
- Working capital buffer calculation
- Multi-period (30/60/90 day) projections
- Basic shortfall risk assessment
- GST timing lag simulation (common MSME issue)

Future AI extensions can plug into the placeholder methods.
No external dependencies required.
"""

import argparse
from datetime import datetime, timedelta


def calculate_net_daily_cashflow(avg_daily_inflows: float, avg_daily_outflows: float) -> float:
    """Calculate average net daily cash flow."""
    return avg_daily_inflows - avg_daily_outflows


def estimate_working_capital_need(
    net_daily: float,
    days_horizon: int = 30,
    receivables_delay_days: int = 45,
    payables_delay_days: int = 30,
    gst_lag_days: int = 20
) -> dict:
    """
    Estimate working capital requirement considering typical MSME delays.
    
    Args:
        net_daily: Average net daily cash flow
        days_horizon: Projection period
        receivables_delay_days: Typical days until invoices are paid
        payables_delay_days: Typical days until you pay suppliers
        gst_lag_days: Approximate lag for GST input credit realization
    
    Returns:
        Dictionary with estimates and risk indicators
    """
    # Base working capital from net flow
    base_wc = max(0, -net_daily * days_horizon)
    
    # Additional buffer for receivables delay (money locked in invoices)
    # Simplified: assume portion of daily inflows is delayed
    receivables_buffer = abs(net_daily) * (receivables_delay_days / 30) * 0.6 if net_daily > 0 else 0
    
    # GST lag buffer (common pain point for MSMEs)
    gst_buffer = abs(net_daily) * (gst_lag_days / 30) * 0.25
    
    total_wc_need = base_wc + receivables_buffer + gst_buffer
    
    # Simple risk score (0-100)
    risk_score = min(100, max(0, int((total_wc_need / (abs(net_daily) * 30 + 1)) * 40)))
    
    return {
        "horizon_days": days_horizon,
        "net_daily_cashflow": round(net_daily, 2),
        "estimated_working_capital_need": round(total_wc_need, 2),
        "receivables_buffer": round(receivables_buffer, 2),
        "gst_lag_buffer": round(gst_buffer, 2),
        "shortfall_risk_score": risk_score,
        "risk_level": "High" if risk_score > 60 else "Medium" if risk_score > 30 else "Low"
    }


def project_cash_position(
    starting_cash: float,
    net_daily: float,
    periods: list = [30, 60, 90]
) -> dict:
    """Project cash position at multiple future points."""
    projections = {}
    for days in periods:
        projected = starting_cash + (net_daily * days)
        projections[f"day_{days}"] = {
            "projected_cash": round(projected, 2),
            "status": "Surplus" if projected >= 0 else "Shortfall"
        }
    return projections


def main():
    parser = argparse.ArgumentParser(
        description="MSME Cash Flow & Working Capital Estimator (Starter)"
    )
    parser.add_argument("--inflows", type=float, default=75000,
                        help="Average daily inflows (INR)")
    parser.add_argument("--outflows", type=float, default=68000,
                        help="Average daily outflows (INR)")
    parser.add_argument("--receivables", type=float, default=150000,
                        help="Current outstanding receivables (INR)")
    parser.add_argument("--payables", type=float, default=60000,
                        help="Current outstanding payables (INR)")
    parser.add_argument("--starting-cash", type=float, default=80000,
                        help="Current cash balance (INR)")
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("MSME AI Cash Flow Estimator - Demo")
    print("=" * 60)
    print(f"Date: {datetime.now().strftime('%Y-%m-%d')}")
    print()
    
    net_daily = calculate_net_daily_cashflow(args.inflows, args.outflows)
    print(f"Average Daily Inflows:     ₹{args.inflows:,.0f}")
    print(f"Average Daily Outflows:    ₹{args.outflows:,.0f}")
    print(f"Net Daily Cash Flow:       ₹{net_daily:,.2f}")
    print(f"Outstanding Receivables:   ₹{args.receivables:,.0f}")
    print(f"Outstanding Payables:      ₹{args.payables:,.0f}")
    print(f"Starting Cash:             ₹{args.starting_cash:,.0f}")
    print()
    
    # Working capital estimates for different horizons
    for horizon in [30, 60, 90]:
        wc = estimate_working_capital_need(net_daily, days_horizon=horizon)
        print(f"--- {horizon}-Day Horizon ---")
        print(f"  Estimated WC Need:      ₹{wc['estimated_working_capital_need']:,.0f}")
        print(f"  Receivables Buffer:     ₹{wc['receivables_buffer']:,.0f}")
        print(f"  GST Lag Buffer:         ₹{wc['gst_lag_buffer']:,.0f}")
        print(f"  Shortfall Risk:         {wc['risk_level']} ({wc['shortfall_risk_score']}/100)")
        print()
    
    # Cash position projections
    projections = project_cash_position(args.starting_cash, net_daily)
    print("Cash Position Projections:")
    for period, data in projections.items():
        print(f"  {period.replace('_', ' ').title()}: ₹{data['projected_cash']:,.0f} ({data['status']})")
    
    print()
    print("Note: This is a starter demo. Real AI enhancements could include")
    print("transaction categorization, anomaly detection, and natural language queries.")
    print("=" * 60)


if __name__ == "__main__":
    main()
