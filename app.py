import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import json
import random

st.set_page_config(
    page_title="InvestAI Advisor",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "portfolio" not in st.session_state:
    st.session_state.portfolio = {
        "holdings": [
            {
                "symbol": "VTI",
                "shares": 50,
                "avg_price": 220.50,
                "current_price": 245.80,
            },
            {
                "symbol": "AAPL",
                "shares": 30,
                "avg_price": 145.00,
                "current_price": 178.25,
            },
            {
                "symbol": "GOOGL",
                "shares": 10,
                "avg_price": 2800.00,
                "current_price": 2950.00,
            },
            {
                "symbol": "BND",
                "shares": 100,
                "avg_price": 75.00,
                "current_price": 72.50,
            },
        ]
    }

if "risk_tolerance" not in st.session_state:
    st.session_state.risk_tolerance = 5

if "investment_amount" not in st.session_state:
    st.session_state.investment_amount = 50000

investment_knowledge = {
    "stocks": {
        "description": "Stocks represent ownership in companies. They offer higher potential returns but come with higher volatility.",
        "risk_level": "Medium to High",
        "typical_return": "7-10% annually (historical)",
        "best_for": "Long-term growth, retirement accounts",
    },
    "bonds": {
        "description": "Bonds are debt instruments. They provide steady income through interest payments with lower risk.",
        "risk_level": "Low to Medium",
        "typical_return": "3-5% annually",
        "best_for": "Income generation, capital preservation",
    },
    "etfs": {
        "description": "Exchange-traded funds hold diversified portfolios of stocks, bonds, or other assets.",
        "risk_level": "Varies (depends on underlying assets)",
        "typical_return": "Varies (5-12% typically)",
        "best_for": "Diversification, low-cost investing",
    },
    "crypto": {
        "description": "Digital currencies with high volatility. High risk, high potential reward.",
        "risk_level": "Very High",
        "typical_return": "Highly variable (-50% to +200%)",
        "best_for": "Speculative investments, small allocation only",
    },
    "index_funds": {
        "description": "Funds that track market indices like S&P 500. Low fees, broad diversification.",
        "risk_level": "Medium",
        "typical_return": "8-10% annually (historical)",
        "best_for": "Passive investors, long-term growth",
    },
}

risk_profiles = {
    1: {"name": "Conservative", "stocks": 20, "bonds": 60, "cash": 20},
    2: {"name": "Conservative", "stocks": 25, "bonds": 55, "cash": 20},
    3: {"name": "Conservative", "stocks": 30, "bonds": 50, "cash": 20},
    4: {"name": "Moderate-Conservative", "stocks": 40, "bonds": 45, "cash": 15},
    5: {"name": "Moderate", "stocks": 50, "bonds": 35, "cash": 15},
    6: {"name": "Moderate", "stocks": 55, "bonds": 30, "cash": 15},
    7: {"name": "Moderate-Aggressive", "stocks": 65, "bonds": 25, "cash": 10},
    8: {"name": "Aggressive", "stocks": 75, "bonds": 20, "cash": 5},
    9: {"name": "Aggressive", "stocks": 80, "bonds": 15, "cash": 5},
    10: {"name": "Very Aggressive", "stocks": 90, "bonds": 10, "cash": 0},
}


def get_ai_response(user_message):
    user_message_lower = user_message.lower()

    responses = []

    if any(word in user_message_lower for word in ["hello", "hi", "hey", "start"]):
        responses.append(
            "Hello! I'm InvestAI, your AI investment advisor. I can help you with:"
        )
        responses.append("• Investment strategies and recommendations")
        responses.append("• Portfolio analysis and optimization")
        responses.append("• Risk assessment and management")
        responses.append("• Retirement planning and calculators")
        responses.append("\nWhat would you like to know?")

    elif any(
        word in user_message_lower
        for word in ["help", "what can you do", "capabilities"]
    ):
        responses.append("I can assist you with:")
        responses.append(
            "📊 **Investment Advice** - General guidance on stocks, bonds, ETFs, and more"
        )
        responses.append(
            "📈 **Portfolio Analysis** - Review your holdings and allocation"
        )
        responses.append(
            "⚠️ **Risk Assessment** - Evaluate your risk tolerance and profile"
        )
        responses.append(
            "🧮 **Calculators** - Compound interest, retirement projections"
        )
        responses.append("💡 **Rebalancing** - Suggestions to optimize your portfolio")
        responses.append("\nJust ask me a question!")

    elif any(word in user_message_lower for word in ["stock", "stocks"]):
        responses.append(
            "**Stocks** represent ownership in companies. Here's what you should know:"
        )
        responses.append(f"\n📌 **{investment_knowledge['stocks']['description']}*")
        responses.append(
            f"\n⚡ **Risk Level:** {investment_knowledge['stocks']['risk_level']}"
        )
        responses.append(
            f"\n💰 **Typical Return:** {investment_knowledge['stocks']['typical_return']}"
        )
        responses.append(
            f"\n🎯 **Best For:** {investment_knowledge['stocks']['best_for']}"
        )

        if "portfolio" in user_message_lower or "my" in user_message_lower:
            responses.append(
                "\n\nYou currently have stocks like VTI, AAPL, and GOOGL in your portfolio."
            )

    elif any(word in user_message_lower for word in ["bond", "bonds"]):
        responses.append("**Bonds** are fixed-income securities. Here's the breakdown:")
        responses.append(f"\n📌 **{investment_knowledge['bonds']['description']}*")
        responses.append(
            f"\n⚡ **Risk Level:** {investment_knowledge['bonds']['risk_level']}"
        )
        responses.append(
            f"\n💰 **Typical Return:** {investment_knowledge['bonds']['typical_return']}"
        )
        responses.append(
            f"\n🎯 **Best For:** {investment_knowledge['bonds']['best_for']}"
        )

    elif any(word in user_message_lower for word in ["etf", "etfs"]):
        responses.append(
            "**ETFs (Exchange-Traded Funds)** are great for diversification:"
        )
        responses.append(f"\n📌 **{investment_knowledge['etfs']['description']}*")
        responses.append(
            f"\n⚡ **Risk Level:** {investment_knowledge['etfs']['risk_level']}"
        )
        responses.append(
            f"\n💰 **Typical Return:** {investment_knowledge['etfs']['typical_return']}"
        )
        responses.append(
            f"\n🎯 **Best For:** {investment_knowledge['etfs']['best_for']}"
        )
        responses.append(
            "\n💡 **Popular ETFs:** VTI (Total Stock Market), SPY (S&P 500), QQQ (NASDAQ)"
        )

    elif any(word in user_message_lower for word in ["crypto", "bitcoin", "ethereum"]):
        responses.append("**Cryptocurrencies** are highly volatile digital assets:")
        responses.append(f"\n📌 **{investment_knowledge['crypto']['description']}*")
        responses.append(
            f"\n⚡ **Risk Level:** {investment_knowledge['crypto']['risk_level']}"
        )
        responses.append(
            "\n⚠️ **Warning:** Only invest what you can afford to lose. Limit crypto to 1-5% of portfolio."
        )

    elif any(
        word in user_message_lower
        for word in ["diversif", "diverse", "allocation", "allocate"]
    ):
        responses.append(
            "**Diversification** is key to managing risk. Here's my recommendation:"
        )

        profile = risk_profiles[st.session_state.risk_tolerance]
        responses.append(
            f"\nBased on your risk tolerance ({st.session_state.risk_tolerance}/10 - **{profile['name']}**):"
        )
        responses.append(f"• Stocks: {profile['stocks']}%")
        responses.append(f"• Bonds: {profile['bonds']}%")
        responses.append(f"• Cash: {profile['cash']}%")

        responses.append("\n💡 **Tips:**")
        responses.append("• Don't put all eggs in one basket")
        responses.append("• Rebalance annually or when allocations drift >5%")
        responses.append("• Consider low-cost index funds for broad exposure")

    elif any(word in user_message_lower for word in ["risk", "tolerance"]):
        responses.append("**Risk Assessment** is crucial for investment success:")
        responses.append(
            f"\nYour current risk tolerance: **{st.session_state.risk_tolerance}/10**"
        )

        profile = risk_profiles[st.session_state.risk_tolerance]
        responses.append(f"\nThis makes you a **{profile['name']}** investor.")
        responses.append(
            f"Recommended allocation: {profile['stocks']}% stocks, {profile['bonds']}% bonds, {profile['cash']}% cash"
        )

        if st.session_state.risk_tolerance <= 3:
            responses.append(
                "\n💡 Consider focusing on bonds, CDs, and dividend-paying stocks for stability."
            )
        elif st.session_state.risk_tolerance >= 8:
            responses.append(
                "\n💡 You can handle volatility well. Consider growth stocks and some alternatives."
            )

    elif any(word in user_message_lower for word in ["portfolio", "holdings", "hold"]):
        holdings = st.session_state.portfolio["holdings"]
        total_value = sum(h["shares"] * h["current_price"] for h in holdings)

        responses.append(f"**Your Portfolio:**")

        for h in holdings:
            value = h["shares"] * h["current_price"]
            gain_loss = ((h["current_price"] - h["avg_price"]) / h["avg_price"]) * 100
            emoji = "📈" if gain_loss >= 0 else "📉"
            responses.append(
                f"\n{h['symbol']}: {h['shares']} shares @ ${h['current_price']:.2f} {emoji} {gain_loss:+.2f}%"
            )

        responses.append(f"\n💰 **Total Value:** ${total_value:,.2f}")

    elif any(word in user_message_lower for word in ["rebalance", "rebalanc"]):
        responses.append("**Portfolio Rebalancing** recommendations:")

        current_value = sum(
            h["shares"] * h["current_price"]
            for h in st.session_state.portfolio["holdings"]
        )
        stock_value = sum(
            h["shares"] * h["current_price"]
            for h in st.session_state.portfolio["holdings"]
            if h["symbol"] not in ["BND", "AGG"]
        )
        bond_value = current_value - stock_value

        stock_pct = (stock_value / current_value) * 100
        bond_pct = (bond_value / current_value) * 100

        profile = risk_profiles[st.session_state.risk_tolerance]

        responses.append(
            f"\nCurrent allocation: {stock_pct:.1f}% stocks, {bond_pct:.1f}% bonds"
        )
        responses.append(
            f"Target allocation: {profile['stocks']}% stocks, {profile['bonds']}% bonds"
        )

        if abs(stock_pct - profile["stocks"]) > 5:
            if stock_pct > profile["stocks"]:
                responses.append(
                    "\n⚠️ You're overweight in stocks. Consider selling some to buy bonds."
                )
            else:
                responses.append(
                    "\n⚠️ You're underweight in stocks. Consider adding to your stock positions."
                )

    elif any(word in user_message_lower for word in ["retire", "retirement"]):
        responses.append("**Retirement Planning** strategies:")
        responses.append("\n📌 **Key Principles:**")
        responses.append("• Start early - compound interest is powerful")
        responses.append("• Maximize tax-advantaged accounts (401k, IRA)")
        responses.append("• Target 70-80% of pre-retirement income")
        responses.append("• Use the 4% rule for sustainable withdrawals")

        responses.append("\n💡 **Recommended Portfolio by Age:**")
        responses.append("• 20s-30s: 80-90% stocks (aggressive growth)")
        responses.append("• 40s: 70-80% stocks (growth)")
        responses.append("• 50s: 50-60% stocks (balanced)")
        responses.append("• 60s+: 30-40% stocks (conservative)")

    elif any(
        word in user_message_lower for word in ["compound", "interest", "calculator"]
    ):
        responses.append("**Investment Calculators** are available in the right panel!")
        responses.append("\nYou can use:")
        responses.append("• Compound Interest Calculator")
        responses.append("• Retirement Projection")
        responses.append("• Risk/Reward Analysis")

        principal = 10000
        rate = 0.07
        years = 20
        future_value = principal * ((1 + rate) ** years - 1) / rate

        responses.append(
            f"\nExample: $10,000 invested at 7% for 20 years = **${future_value:,.2f}**"
        )

    elif any(word in user_message_lower for word in ["recommend", "suggest", "advice"]):
        profile = risk_profiles[st.session_state.risk_tolerance]

        responses.append(
            f"**Investment Recommendations** for a {profile['name']} investor:"
        )

        if profile["stocks"] >= 70:
            responses.append("\n📈 **High Growth Stocks:**")
            responses.append("• VTI - Total Stock Market ETF")
            responses.append("• VOO - S&P 500 ETF")
            responses.append("• QQQ - NASDAQ 100 ETF")
            responses.append("• Individual growth stocks")

        elif profile["stocks"] >= 40:
            responses.append("\n⚖️ **Balanced Approach:**")
            responses.append("• VTI - Core stock position")
            responses.append("• VOO - S&P 500 ETF")
            responses.append("• BND - Total Bond Market ETF")
            responses.append("• VNQ - Real Estate ETF")

        else:
            responses.append("\n🛡️ **Conservative Options:**")
            responses.append("• BND - Total Bond Market")
            responses.append("• AGG - Aggregate Bonds")
            responses.append("• VNQ - Real Estate (for income)")
            responses.append("• TIPS - Treasury Inflation-Protected")

        responses.append(
            f"\nBased on ${st.session_state.investment_amount:,} investment amount"
        )

    elif any(word in user_message_lower for word in ["market", "today", "news"]):
        responses.append("**Market Overview:**")
        responses.append("\n📊 **General Principles:**")
        responses.append("• Markets fluctuate - stay focused on long-term goals")
        responses.append("• Dollar-cost averaging reduces timing risk")
        responses.append("• Historically, markets trend upward over time")
        responses.append("• Diversification is your best protection")

        responses.append("\n💡 **Current Tips:**")
        responses.append("• Consider systematic investments monthly")
        responses.append("• Maintain emergency fund (3-6 months expenses)")
        responses.append("• Review and rebalance annually")

    elif any(word in user_message_lower for word in ["thank", "thanks"]):
        responses.append("You're welcome! 😊")
        responses.append(
            "\nFeel free to ask more questions about investing. I'm here to help!"
        )

    else:
        responses.append("I'd be happy to help with investment questions!")
        responses.append("\nHere are some topics I can assist with:")
        responses.append("• 📈 Stocks, bonds, ETFs, and other investments")
        responses.append("• ⚖️ Portfolio diversification and allocation")
        responses.append("• ⚠️ Risk assessment and management")
        responses.append("• 🧮 Investment calculators")
        responses.append("• 💡 General investment advice")
        responses.append("\nTry asking about any of these topics!")

    return "\n".join(responses)


def calculate_compound_interest(principal, rate, years, monthly_contribution=0):
    r = rate / 100
    if monthly_contribution > 0:
        future_value = principal * (1 + r / 12) ** (years * 12)
        future_value += monthly_contribution * (
            ((1 + r / 12) ** (years * 12) - 1) / (r / 12)
        )
    else:
        future_value = principal * (1 + r) ** years
    return future_value


def calculate_retirement(
    current_age, retirement_age, current_savings, monthly_contribution, desired_income
):
    years = retirement_age - current_age
    rate = 7

    future_savings = calculate_compound_interest(
        current_savings, rate, years, monthly_contribution
    )

    annual_income_needed = desired_income
    retirement_years = 30
    safe_withdrawal = 0.04
    needed_at_retirement = annual_income_needed / safe_withdrawal

    return future_savings, needed_at_retirement


CSS = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif !important;
    }
    
    .stApp {
        background: #0F1419;
    }
    
    .chat-container {
        background: #192734;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 12px;
        border: 1px solid #38444D;
    }
    
    .user-message {
        background: #1E3A5F;
        border-radius: 12px;
        padding: 12px 16px;
        margin: 8px 0;
        color: #FFFFFF;
    }
    
    .bot-message {
        background: #192734;
        border-radius: 12px;
        padding: 12px 16px;
        margin: 8px 0;
        border: 1px solid #38444D;
    }
    
    .metric-card {
        background: #192734;
        border-radius: 12px;
        padding: 16px;
        border: 1px solid #38444D;
    }
    
    .sidebar .stSelectbox, .sidebar .stSlider, .sidebar .stNumberInput {
        background: #192734;
    }
    
    div[data-testid="stMetricValue"] {
        font-size: 24px !important;
        font-weight: 700;
    }
    
    .stTextInput > div > div > input {
        background: #192734;
        border: 1px solid #38444D;
        border-radius: 8px;
    }
    
    .stButton > button {
        background: #1E3A5F;
        border: 1px solid #38444D;
        border-radius: 8px;
    }
    
    h1, h2, h3 {
        color: #FFFFFF !important;
    }
    
    .stMarkdown {
        color: #8899A6;
    }
    
    div[data-testid="stChatMessage"] {
        animation: fadeIn 0.3s ease-in;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

col_main, col_sidebar = st.columns([7, 3])

with col_main:
    st.title("📈 InvestAI Advisor")
    st.markdown("### Your AI-Powered Investment Assistant")

    for i, msg in enumerate(st.session_state.chat_history):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    user_input = st.chat_input("Ask about investments...")

    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        response = get_ai_response(user_input)
        st.session_state.chat_history.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.markdown(response)

    st.markdown("---")
    st.markdown("### 💬 Start a Conversation")
    quick_options = [
        "Tell me about stocks",
        "What's my risk profile?",
        "How should I diversify?",
        "Rebalance my portfolio",
    ]

    cols = st.columns(2)
    for i, option in enumerate(quick_options):
        if cols[i % 2].button(option, key=f"quick_{i}"):
            st.session_state.chat_history.append({"role": "user", "content": option})
            response = get_ai_response(option)
            st.session_state.chat_history.append(
                {"role": "assistant", "content": response}
            )
            st.rerun()

with col_sidebar:
    st.markdown("## ⚙️ Your Profile")

    risk_tolerance = st.slider(
        "Risk Tolerance",
        1,
        10,
        st.session_state.risk_tolerance,
        help="1 = Conservative, 10 = Aggressive",
    )
    st.session_state.risk_tolerance = risk_tolerance

    profile = risk_profiles[risk_tolerance]
    st.markdown(f"**Profile:** {profile['name']}")

    investment_amount = st.number_input(
        "Investment Amount ($)",
        min_value=1000,
        value=st.session_state.investment_amount,
        step=1000,
    )
    st.session_state.investment_amount = investment_amount

    st.markdown("---")
    st.markdown("## 📊 Portfolio Summary")

    holdings = st.session_state.portfolio["holdings"]
    total_value = sum(h["shares"] * h["current_price"] for h in holdings)
    total_cost = sum(h["shares"] * h["avg_price"] for h in holdings)
    total_gain_loss = total_value - total_cost
    total_gain_loss_pct = (total_gain_loss / total_cost) * 100

    st.markdown(f"**Total Value:**")
    st.markdown(f"### ${total_value:,.2f}")

    col1, col2 = st.columns(2)
    with col1:
        st.metric(
            "Gain/Loss", f"${total_gain_loss:,.2f}", f"{total_gain_loss_pct:+.2f}%"
        )
    with col2:
        st.metric("Holdings", len(holdings), "4")

    st.markdown("---")
    st.markdown("### 📈 Allocation")

    allocation_data = pd.DataFrame(
        {"Type": ["Stocks", "Bonds"], "Value": [total_value * 0.85, total_value * 0.15]}
    )

    chart_data = pd.DataFrame(
        {
            "Asset": ["Stocks (VTI, AAPL, GOOGL)", "Bonds (BND)"],
            "Value": [total_value * 0.85, total_value * 0.15],
        }
    )

    st.bar_chart(chart_data.set_index("Asset"))

    st.markdown("---")
    st.markdown("## 🧮 Calculators")

    calc_tabs = st.tabs(["Compound Interest", "Retirement"])

    with calc_tabs[0]:
        p_principal = st.number_input("Principal ($)", value=10000, key="p_principal")
        p_rate = st.slider("Annual Rate (%)", 1, 15, 7, key="p_rate")
        p_years = st.slider("Years", 1, 40, 20, key="p_years")
        p_monthly = st.number_input(
            "Monthly Contribution ($)", value=500, key="p_monthly"
        )

        if st.button("Calculate", key="calc_compound"):
            result = calculate_compound_interest(
                p_principal, p_rate, p_years, p_monthly
            )
            st.success(f"Future Value: ${result:,.2f}")

            total_contributed = p_principal + (p_monthly * 12 * p_years)
            total_interest = result - total_contributed
            st.info(
                f"Total Contributions: ${total_contributed:,} | Interest Earned: ${total_interest:,.2f}"
            )

    with calc_tabs[1]:
        r_age = st.number_input("Current Age", 18, 70, 30)
        r_retire_age = st.number_input("Retirement Age", r_age + 1, 80, 65)
        r_savings = st.number_input("Current Savings ($)", value=50000)
        r_monthly = st.number_input("Monthly Contribution ($)", value=1000)
        r_income = st.number_input("Desired Annual Income ($)", value=60000)

        if st.button("Calculate Retirement", key="calc_retire"):
            future_savings, needed = calculate_retirement(
                r_age, r_retire_age, r_savings, r_monthly, r_income
            )

            if future_savings >= needed:
                st.success(f"Projected Savings: ${future_savings:,.2f} ✓")
                st.info(f"You'll need ${needed:,.2f} at retirement. You're on track!")
            else:
                st.warning(f"Projected Savings: ${future_savings:,.2f}")
                st.info(
                    f"You'll need ${needed:,.2f} at retirement. Consider increasing contributions."
                )

    st.markdown("---")
    if st.button("Clear Chat History", key="clear_chat"):
        st.session_state.chat_history = []
        st.rerun()
