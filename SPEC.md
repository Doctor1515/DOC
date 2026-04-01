# Investment Advisor AI Agent - Specification

## 1. Project Overview

**Project Name:** InvestAI Advisor  
**Type:** AI-powered investment advisory chatbot  
**Core Functionality:** An AI agent that provides investment recommendations, portfolio analysis, and financial advice through an interactive Streamlit-based chatbot interface.  
**Target Users:** Individual investors seeking automated investment guidance

## 2. UI/UX Specification

### Layout Structure
- **Single-page Streamlit app** with two main columns
- **Left column (70%):** Chat interface with message history
- **Right column (30%):** User profile & portfolio summary panel

### Visual Design
- **Color Palette:**
  - Primary: `#1E3A5F` (Deep Navy)
  - Secondary: `#2ECC71` (Emerald Green - for positive/gains)
  - Accent: `#E74C3C` (Red - for risk/losses)
  - Background: `#0F1419` (Dark charcoal)
  - Card Background: `#192734` (Slate blue)
  - Text Primary: `#FFFFFF`
  - Text Secondary: `#8899A6`

- **Typography:**
  - Font Family: Inter, sans-serif
  - Headings: 24px bold
  - Body: 16px regular
  - Chat messages: 14px

- **Spacing:**
  - Container padding: 20px
  - Card padding: 16px
  - Message gap: 12px

- **Visual Effects:**
  - Cards with subtle border (`1px solid #38444D`)
  - Smooth message animations (fade-in)
  - Gradient accents on key metrics
  - Rounded corners (12px)

### Components
1. **Chat Messages:**
   - User messages: Right-aligned, `#1E3A5F` background
   - Bot messages: Left-aligned, `#192734` background
   - Timestamps below messages

2. **Input Area:**
   - Text input with placeholder "Ask about investments..."
   - Send button with icon
   - Clear chat button

3. **Portfolio Panel:**
   - Investment type selector (Stocks, Bonds, Crypto, ETFs)
   - Risk tolerance slider (1-10)
   - Initial investment amount input
   - Portfolio allocation donut chart

4. **Metrics Display:**
   - Portfolio value
   - Projected returns
   - Risk score
   - Allocation breakdown

## 3. Functionality Specification

### Core Features
1. **Investment Chatbot:**
   - Natural language queries about investment strategies
   - Stock and market information requests
   - Portfolio performance questions
   - Risk assessment queries

2. **Portfolio Management:**
   - Add/remove holdings
   - View portfolio allocation
   - Track investment performance
   - Rebalancing suggestions

3. **Investment Recommendations:**
   - Risk-based suggestions
   - Diversification advice
   - Sector-based recommendations
   - Dollar-cost averaging guidance

4. **Simulation Tools:**
   - Compound interest calculator
   - Retirement projection
   - Risk/reward scenario analysis

### User Interactions
- Type message → Send → Get AI response
- Adjust risk tolerance → Get updated recommendations
- Add portfolio holdings → View allocation updates
- Use calculators → See projections

### Data Handling
- Session state for chat history
- Portfolio data stored in Streamlit session state
- No persistent database (demo purposes)

### Edge Cases
- Empty queries → Show helpful prompt
- Invalid numbers → Show error message
- Very long queries → Truncate gracefully

## 4. Acceptance Criteria

1. ✓ Chat interface loads and accepts user input
2. ✓ AI responds with investment-related advice
3. ✓ User can set risk tolerance and see recommendations
4. ✓ Portfolio panel shows allocation visualization
5. ✓ Calculator functions work correctly
6. ✓ Dark theme applied consistently
7. ✓ Responsive layout works on different screen sizes
8. ✓ No errors in console when running Streamlit
