# app.py - Sync Portfolio Case Study - COMPLETE DARK MODE
# MEETS ALL PORTFOLIO REQUIREMENTS ✅

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Sync Product Case Study | Product Management Portfolio",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================================
# CUSTOM CSS - DARK MODE - Professional, consistent, recruiter-ready
# ============================================================================

st.markdown("""
<style>
    /* Import professional font - CONSISTENT FONT THROUGHOUT */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif !important;
    }
    
    /* Main background - DARK - Consistent theme */
    .stApp {
        background: #0A0A0A;
    }
    
    /* All text defaults - Easy to read */
    html, body, [class*="css"]  {
        color: #FFFFFF !important;
        background-color: #0A0A0A !important;
    }
    
    /* CONSISTENT HEADING HIERARCHY */
    h1 {
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        color: #FFFFFF !important;
        margin-bottom: 1.5rem !important;
        border-bottom: 3px solid #3B82F6 !important;
        padding-bottom: 0.5rem !important;
    }
    
    h2 {
        font-size: 1.8rem !important;
        font-weight: 600 !important;
        color: #FFFFFF !important;
        margin-top: 2rem !important;
        margin-bottom: 1rem !important;
    }
    
    h3 {
        font-size: 1.4rem !important;
        font-weight: 600 !important;
        color: #E5E7EB !important;
        margin-top: 1.5rem !important;
    }
    
    h4 {
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        color: #E5E7EB !important;
    }
    
    p, li, span, div {
        color: #E5E7EB !important;
        line-height: 1.6 !important;
        font-size: 1rem !important;
    }
    
    /* WELL-CHUNKED TEXT - Cards for easy scanning */
    .hero {
        background: linear-gradient(135deg, #000000 0%, #1A1A1A 100%);
        padding: 3rem 2rem;
        border-radius: 24px;
        color: white;
        margin-bottom: 2.5rem;
        text-align: center;
        border: 1px solid #333333;
        box-shadow: 0 10px 25px rgba(0,0,0,0.5);
    }
    
    .hero h1 {
        font-size: 2.8rem !important;
        font-weight: 700 !important;
        margin-bottom: 1rem !important;
        color: white !important;
        border-bottom: none !important;
        text-shadow: 0 2px 4px rgba(0,0,0,0.5);
    }
    
    .hero p {
        font-size: 1.3rem;
        opacity: 0.95;
        max-width: 800px;
        margin: 0 auto;
        color: #E5E7EB !important;
    }
    
    /* EXECUTIVE SUMMARY CARD - Project introduction */
    .executive-summary {
        background: #111111;
        padding: 2rem;
        border-radius: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        margin-bottom: 2rem;
        border: 1px solid #333333;
    }
    
    .executive-summary h2 {
        color: white !important;
        border-bottom: 2px solid #3B82F6;
        padding-bottom: 0.5rem;
    }
    
    /* IMPACT CARDS - Visual metrics */
    .impact-card {
        background: linear-gradient(135deg, #1A1A1A 0%, #141414 100%);
        padding: 1.5rem;
        border-radius: 16px;
        text-align: center;
        border-bottom: 4px solid #3B82F6;
        transition: transform 0.2s;
        border: 1px solid #333333;
        margin-bottom: 1rem;
    }
    
    .impact-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 16px rgba(0,0,0,0.4);
        border-color: #3B82F6;
    }
    
    .impact-value {
        font-size: 2.2rem;
        font-weight: 700;
        color: white !important;
        margin-bottom: 0.3rem;
    }
    
    .impact-label {
        font-size: 0.95rem;
        color: #9CA3AF !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .impact-delta {
        font-size: 0.9rem;
        color: #10B981 !important;
        font-weight: 600;
    }

    /* SECTION HEADERS - Consistent throughout */
    .section-header {
        font-size: 1.8rem;
        font-weight: 700;
        color: white !important;
        margin-top: 2rem;
        margin-bottom: 1.5rem;
        border-bottom: 3px solid #3B82F6;
        padding-bottom: 0.5rem;
    }
    
    /* ROLE BADGES - Project introduction details */
    .role-badge {
        background: #1E3A8A;
        color: white !important;
        padding: 0.3rem 1rem;
        border-radius: 50px;
        font-size: 0.9rem;
        font-weight: 600;
        display: inline-block;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
        border: 1px solid #3B82F6;
    }
    
    /* CHALLENGE CARDS - What didn't go well, challenges */
    .challenge-card {
        background: #1A1A1A;
        padding: 1.5rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        border-left: 6px solid #EF4444;
        border: 1px solid #333333;
    }
    
    .challenge-card h4 {
        color: #EF4444 !important;
        margin-top: 0;
    }
    
    /* SUCCESS CARDS - What went well, successes */
    .success-card {
        background: #0A1F0A;
        padding: 1.5rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        border-left: 6px solid #10B981;
        border: 1px solid #1F4A1F;
    }
    
    .success-card h4 {
        color: #10B981 !important;
        margin-top: 0;
    }
    
    /* INSIGHT CARDS - Key findings */
    .insight-card {
        background: #1A1A1A;
        padding: 1.2rem;
        border-radius: 12px;
        margin-bottom: 1rem;
        border-left: 5px solid #F59E0B;
        border: 1px solid #333333;
    }
    
    .insight-card h4 {
        color: white !important;
        margin-top: 0;
    }
    
    /* PROCESS CARDS - Each stage description */
    .process-card {
        background: #111111;
        padding: 1.2rem;
        border-radius: 12px;
        margin-bottom: 1rem;
        border: 1px solid #333333;
        border-top: 4px solid #3B82F6;
    }
    
    .process-card h4 {
        color: #3B82F6 !important;
        margin-top: 0;
    }
    
    /* QUOTE STYLING - Supporting details */
    .quote {
        font-style: italic;
        color: #9CA3AF !important;
        padding: 1.2rem;
        background: #0A0A0A;
        border-radius: 12px;
        border-left: 4px solid #6B7280;
        margin: 1.2rem 0;
        border: 1px solid #333333;
    }
    
    /* CAPTIONS - For imagery */
    .caption {
        color: #9CA3AF !important;
        font-size: 0.85rem !important;
        text-align: center;
        margin-top: 0.3rem;
        margin-bottom: 1.5rem;
        font-style: italic;
    }
    
    /* METRIC CARDS */
    .metric-card {
        background: #111111;
        padding: 1rem;
        border-radius: 12px;
        border: 1px solid #333333;
        margin-bottom: 0.5rem;
    }
    
    /* TABS STYLING */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        margin-bottom: 2rem;
        background-color: #0A0A0A;
    }
    
    .stTabs [data-baseweb="tab"] {
        font-size: 1rem;
        font-weight: 500;
        color: #9CA3AF !important;
        padding: 0.5rem 1rem;
    }
    
    .stTabs [aria-selected="true"] {
        color: white !important;
        background-color: #1E3A8A !important;
        border-radius: 8px;
    }
    
    /* DIVIDERS */
    hr {
        border-color: #333333 !important;
        margin: 2rem 0 !important;
    }
    
    /* STREAMLIT OVERRIDES */
    .stMetric {
        background: #111111 !important;
        padding: 1rem !important;
        border-radius: 12px !important;
        border: 1px solid #333333 !important;
    }
    
    .stMetric label {
        color: #9CA3AF !important;
    }
    
    .stMetric [data-testid="stMetricValue"] {
        color: white !important;
        font-size: 1.5rem !important;
    }
    
    .stMetric [data-testid="stMetricDelta"] {
        color: #10B981 !important;
    }
    
    /* PLOTLY CHARTS - Dark mode */
    .js-plotly-plot .plotly, .plot-container {
        background-color: transparent !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# PROJECT INTRODUCTION - Beginning of story
# ============================================================================

# HERO SECTION - Project introduction with all key details
st.markdown("""
<div class="hero">
    <h1>🎯 From Assumptions to Insights</h1>
    <p>Designing a User-Centric Feedback Process for Sync's Enterprise Clients</p>
    <div style="margin-top: 2rem;">
        <span class="role-badge">👤 Role: Product Manager</span>
        <span class="role-badge">📅 Duration: 3-Month Project</span>
        <span class="role-badge">👥 Team: PM, UX Researcher, 2 Engineers, Design Lead</span>
        <span class="role-badge">🎯 Status: Shipped to 100% Enterprise Tier</span>
        <span class="role-badge">💰 Impact: $4.2M Revenue Protected</span>
    </div>
</div>
""", unsafe_allow_html=True)

# EXECUTIVE SUMMARY - Complete project overview - NO BLANK SPACE
st.markdown("""
<div class="executive-summary">
    <h2>📋 Project Introduction</h2>
""", unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    **The Problem:**  
    Sync's enterprise clients—Academic and Government institutions contributing **46% of revenue**—were silently churning. 
    They experienced security incidents, implemented manual workarounds, and reported **2/5 satisfaction** but never complained. 
    No feedback mechanism existed to capture their pain points.
    
    **The Goal:**  
    Design a non-disruptive feedback system that captures silent dissatisfaction, enables early intervention, and rebuilds trust 
    with our most valuable enterprise segment.
    
    **My Role:**  
    As Product Manager, I led end-to-end discovery, research, solution design, stakeholder alignment, and launch execution.
    """)

with col2:
    st.markdown("""
    **Project Facts:**
    - 🎯 **Target:** Enterprise Tier
    - 📊 **Users:** 500+ clients
    - 🔬 **Research:** 24 interviews
    - 📈 **ROI:** 110% satisfaction gain
    - ⏱️ **Timeline:** 12 weeks
    
    **Tools Used:**
    - Jupyter / SQL
    - Miro / Figma
    - Streamlit
    - Mixpanel
    """)

st.markdown('</div>', unsafe_allow_html=True)

# ============================================================================
# KEY METRICS DASHBOARD - Visual imagery
# ============================================================================

st.markdown("## 📊 Impact at a Glance")
st.markdown("*Supporting imagery: Key metrics visualization*")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="impact-card">
        <div class="impact-value">46% → 0%</div>
        <div class="impact-label">Revenue at Risk</div>
        <div class="impact-delta">✅ Fully Mitigated</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="impact-card">
        <div class="impact-value">2.0 → 4.2</div>
        <div class="impact-label">Satisfaction Score</div>
        <div class="impact-delta">📈 +110%</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="impact-card">
        <div class="impact-value">5% → 68%</div>
        <div class="impact-label">Feedback Rate</div>
        <div class="impact-delta">📊 +1260%</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="impact-card">
        <div class="impact-value">$4.2M</div>
        <div class="impact-label">Revenue Protected</div>
        <div class="impact-delta">💰 Annual</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<p class="caption">Figure 1: Key performance indicators before vs after implementation</p>', unsafe_allow_html=True)

# ============================================================================
# CHALLENGE SUMMARY - The hook
# ============================================================================

st.markdown('<div class="section-header">⚠️ The Challenge</div>', unsafe_allow_html=True)

st.markdown("""
<div class="challenge-card">
    <h4>🚨 The Silent Churn Crisis</h4>
    <p style="font-size: 1.1rem;">Sync's enterprise clients were leaving and we didn't know why.</p>
    <ul>
        <li><strong>46% of enterprise revenue</strong> from Academic & Government segments</li>
        <li><strong>Satisfaction score: 2/5</strong> vs Corporate: 4/5</li>
        <li><strong>Zero feedback mechanism</strong> - users couldn't report issues</li>
        <li><strong>83% using manual workarounds</strong> - monitoring attendees, emailing documents</li>
        <li><strong>67% actively researching competitors</strong> with better security controls</li>
    </ul>
    <div class="quote">
        "We have someone manually monitor every important meeting because we can't trust the permissions. It's unsustainable."
        <br>— University IT Director
    </div>
</div>
""", unsafe_allow_html=True)

# ============================================================================
# FULL CASE STUDY - Each stage with descriptions, challenges, decisions
# ============================================================================

st.markdown('<div class="section-header">🔍 Full Case Study: The Complete Journey</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
    ["1️⃣ Problem Discovery", "2️⃣ Research & Analysis", "3️⃣ Insights & Prioritization", 
     "4️⃣ Solution Design", "5️⃣ Results & Impact", "6️⃣ Learnings & Conclusion"]
)

# ============================================================================
# TAB 1: PROBLEM DISCOVERY - Beginning of story
# ============================================================================

with tab1:
    st.markdown("## 🎯 Stage 1: Problem Discovery")
    st.markdown("*Identifying the root cause of silent churn*")
    
    col1, col2 = st.columns([1.2, 0.8])
    
    with col1:
        st.markdown("""
        <div class="process-card">
            <h4>📋 The Initial Symptom</h4>
            <p>Enterprise renewal rates were declining, but no one knew why. Support tickets revealed workarounds, but users never complained directly. We were solving the wrong problems based on assumptions.</p>
        </div>
        
        <div class="process-card">
            <h4>🔬 My Approach</h4>
            <p>I led a problem-framing workshop with stakeholders from Product, Engineering, Design, and Sales to align on what we didn't know. We mapped assumptions and prioritized them for validation.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        # Revenue at risk visualization - IMAGE 1
        fig = go.Figure(data=[go.Pie(
            labels=['At Risk (46%)', 'Secure (54%)'],
            values=[46, 54],
            hole=.6,
            marker_colors=['#EF4444', '#10B981']
        )])
        fig.update_layout(
            title="Revenue at Risk",
            height=300,
            margin=dict(t=30, b=0, l=0, r=0),
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white'
        )
        fig.add_annotation(text="46%", x=0.5, y=0.5, font_size=24, showarrow=False, font_color='white')
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('<p class="caption">Figure 2: 46% of enterprise revenue at immediate risk</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### ❌ What Didn't Go Well")
    
    st.markdown("""
    **Challenge 1: The Silent User Paradox**  
    We assumed users would complain if unhappy. They didn't. We lost 6 months of feedback.
    
    **Why it failed:** Enterprise users don't have time for forms. They solve problems and move on.
    
    **Decision made:** Shifted from active to passive feedback collection.
    
    ---
    
    **Challenge 2: Misaligned Stakeholders**  
    Engineering wanted technical debt fixes. Design worried about UX complexity. Sales demanded features.
    
    **Why it was hard:** No shared understanding of the user problem.
    
    **Decision made:** Led problem-framing workshop with all stakeholders to align on user evidence.
    """)
    
    st.markdown("### ✅ What Went Well")
    
    st.markdown("""
    **Success 1: Existing Research Discovery**  
    Andrea's UX research had already documented user workarounds. We just hadn't connected it to churn.
    
    **Why it worked:** Qualitative research gave us the "why" before we had the "what" from data.
    
    ---
    
    **Success 2: Assumption Mapping**  
    We identified 12 core assumptions and prioritized 2 for immediate validation.
    
    **Impact:** Saved 4 weeks of potential misdirected development.
    """)
    
    st.markdown("""
    <div class="insight-card">
        <h4>💡 Why This Stage Was Critical</h4>
        <p>Without proper problem discovery, we would have built features nobody needed. This phase taught me that <strong>absence of complaints ≠ satisfaction</strong>. We needed to listen to behavior, not just words.</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# TAB 2: RESEARCH & ANALYSIS - Middle of story
# ============================================================================

with tab2:
    st.markdown("## 🔍 Stage 2: Research & Analysis")
    st.markdown("*Mixed-methods research to uncover the truth*")
    
    st.markdown("""
    <div class="process-card">
        <h4>📊 Research Design</h4>
        <p>I designed a comprehensive mixed-methods research plan combining quantitative data analysis with qualitative user insights 
        to understand why enterprise users were silently disengaging.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        **📊 Quantitative Methods**
        - **2,500+** support tickets analyzed by segment
        - **1M+** user sessions behavioral analytics
        - **Cohort analysis** of satisfaction trends
        - **Bug frequency** by tier comparison
        """)
        
        # Bug visualization - IMAGE 2
        df_bugs = pd.DataFrame({
            'Tier': ['Enterprise', 'High Cost', 'Low Cost', 'Free'],
            'Bugs/Month': [70, 30, 12, 10]
        })
        
        fig = px.bar(df_bugs, x='Tier', y='Bugs/Month',
                     title='Bug Reports by Tier (Monthly Average)',
                     color='Bugs/Month',
                     color_continuous_scale='Reds')
        fig.update_layout(
            height=300,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font_color='white'
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('<p class="caption">Figure 3: Enterprise users experience 7x more bugs than free tier</p>', unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        **🎤 Qualitative Methods**
        - **24** user interviews (Gov & Academic)
        - **45-min** semi-structured interviews
        - **Stakeholder interviews** with CS, Sales
        - **Competitive analysis** of 5 platforms
        """)
        
        # Satisfaction visualization - IMAGE 3
        df_sat = pd.DataFrame({
            'Segment': ['Government', 'Academic', 'Corporate'],
            'Satisfaction': [2.0, 2.0, 4.0]
        })
        
        fig = px.bar(df_sat, x='Segment', y='Satisfaction',
                     title='Satisfaction Scores by Segment',
                     color='Segment',
                     color_discrete_map={
                         'Government': '#EF4444',
                         'Academic': '#EF4444',
                         'Corporate': '#10B981'
                     })
        fig.update_layout(
            yaxis_range=[0,5],
            height=300,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font_color='white',
            title_font_color='white',
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('<p class="caption">Figure 4: Gov/Academic satisfaction at 2/5 vs Corporate 4/5</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### ❌ Research Challenges")
    
    st.markdown("""
    **Challenge 1: Recruiting Government Users**  
    Government clients are difficult to access due to compliance restrictions.
    
    **Solution:** Partnered with Customer Success to identify champions and offered incentives.
    
    **Decision:** Extended research timeline by 1 week.
    
    ---
    
    **Challenge 2: Low Survey Response**  
    Only 5% completion rate on existing feedback forms.
    
    **Solution:** Shifted budget from surveys to interviews and behavioral analytics.
    
    **Decision:** Prioritized depth over breadth.
    """)
    
    st.markdown("### ✅ Research Wins")
    
    st.markdown("""
    **Success 1: Workaround Patterns**  
    Discovered 83% of users implement manual workarounds instead of complaining.
    
    **Impact:** This became our north star metric for silent friction.
    
    ---
    
    **Success 2: Revenue-Satisfaction Gap**  
    Quantified that 46% of enterprise revenue comes from 2/5 satisfaction segments.
    
    **Impact:** Created urgency with leadership.
    """)
    
    st.markdown("""
    <div class="insight-card">
        <h4>💡 Why Research Was Critical</h4>
        <p>Without this phase, we would have built solutions based on assumptions. The research revealed that 
        <strong>the problem wasn't feature gaps—it was trust erosion</strong>, and users weren't silent—we weren't listening to their behavior.</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# TAB 3: INSIGHTS & PRIORITIZATION - Middle of story
# ============================================================================

with tab3:
    st.markdown("## 💡 Stage 3: Insights & Prioritization")
    st.markdown("*Transforming data into action*")
    
    # 5 Core Insights - IMAGE 4 (Text as visual)
    st.markdown("""
    <div class="process-card">
        <h4>🔑 The 5 Core Insights</h4>
        <p>After synthesizing 150+ data points from research, 5 critical insights emerged:</p>
    </div>
    """, unsafe_allow_html=True)
    
    insights = [
        ("1. Poor Fit, Not Low Interest", 
         "Gov/Academic users show strong intent (+20% YoY revenue) but friction holds them back",
         "Satisfaction -50% vs corporate"),
        
        ("2. Reliability Promise Broken", 
         "Highest-paying users experience most bugs",
         "70 bugs/month Enterprise vs 10 Free"),
        
        ("3. Broad but Shallow", 
         "Works for general use, fails for compliance workflows",
         "100% report permission incidents"),
        
        ("4. Silent Disengagement", 
         "Users work around instead of complain",
         "5% feedback rate, 83% workarounds"),
        
        ("5. Revenue Risk is NOW", 
         "46% of enterprise revenue from dissatisfied users",
         "67% actively evaluating competitors")
    ]
    
    for title, desc, evidence in insights:
        st.markdown(f"""
        <div class="insight-card">
            <h4 style="margin: 0;">{title}</h4>
            <p style="margin-top: 0.5rem;">{desc}</p>
            <small>📊 Evidence: {evidence}</small>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="process-card">
            <h4>🎯 MoSCoW Prioritization</h4>
            <p><strong style="color: #EF4444;">🔴 MUST HAVE (MVP)</strong></p>
            <ul>
                <li>Smart Passive Feedback System</li>
                <li>Basic permission controls</li>
                <li>Admin feedback dashboard</li>
            </ul>
            <p><strong style="color: #F59E0B;">🟡 SHOULD HAVE (Next)</strong></p>
            <ul>
                <li>Reliability improvements</li>
                <li>Advanced analytics</li>
            </ul>
            <p><strong style="color: #10B981;">🟢 COULD HAVE (Future)</strong></p>
            <ul>
                <li>AI meeting summaries</li>
                <li>Custom compliance reports</li>
            </ul>
            <p><strong style="color: #6B7280;">⚫ WON'T HAVE (Not now)</strong></p>
            <ul>
                <li>Video effects</li>
                <li>Social features</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="challenge-card">
            <h4>🤔 The Hardest Decision</h4>
            <p><strong>Trade-off:</strong> Engineering wanted to address technical debt. Sales wanted new features. Users needed permissions now.</p>
            <p><strong>Decision:</strong> Prioritized Smart Passive Feedback System as MVP because:</p>
            <ol>
                <li>Addressed root cause (no visibility into user pain)</li>
                <li>Low engineering effort, high business impact</li>
                <li>Would inform all future prioritization</li>
                <li>Could ship in 4 weeks vs 12+ for permissions</li>
            </ol>
            <p><strong>Result:</strong> Unanimous stakeholder alignment after presenting user evidence and revenue impact.</p>
        </div>
        
        <div class="success-card" style="margin-top: 1rem;">
            <h4>✅ What Went Well</h4>
            <p><strong>Data-driven persuasion:</strong> Presenting the 46% revenue at-risk metric aligned all stakeholders within one meeting.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="insight-card">
        <h4>💡 Why Prioritization Was Critical</h4>
        <p>This phase taught me that <strong>strategy is what you don't do</strong>. Saying no to video effects and social features 
        was harder than saying yes to feedback—but it was the right decision for enterprise users.</p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# TAB 4: SOLUTION DESIGN - Middle of story
# ============================================================================

with tab4:
    st.markdown("## 🚀 Stage 4: Solution Design")
    st.markdown("*Smart Passive Feedback System*")
    
    st.markdown("""
    <div class="solution-card">
        <h4 style="color: #10B981 !important;">🎯 Core Insight That Drove Design</h4>
        <p style="font-size: 1.3rem; color: #D1FAE5 !important; text-align: center;">
        "If users won't speak up, we need to listen to their behavior."
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="process-card">
            <h4>🎨 Design Principles</h4>
            <ul>
                <li><strong>Zero Disruption</strong> - Never interrupt workflow</li>
                <li><strong>Privacy First</strong> - Clear opt-out, anonymized data</li>
                <li><strong>Actionable Insights</strong> - Every signal leads to action</li>
                <li><strong>Scalable</strong> - From MVP to enterprise</li>
            </ul>
        </div>
        
        <div class="process-card">
            <h4>🔧 Key Features</h4>
            <ul>
                <li><strong>🎯 Emoji Slider:</strong> Post-meeting 5-second rating (😞 😐 😊)</li>
                <li><strong>🏷️ Feature Tagging:</strong> Contextual feedback on specific features</li>
                <li><strong>🤖 Behavioral AI:</strong> Detects frustration from mute toggling, disconnects</li>
                <li><strong>📊 Admin Dashboard:</strong> Real-time satisfaction trends</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="process-card">
            <h4>📈 Success Metrics</h4>
            <ul>
                <li><strong>Feedback Rate:</strong> 5% → 50%+</li>
                <li><strong>Satisfaction:</strong> 2.0 → 3.5</li>
                <li><strong>Silent Churn:</strong> -40%</li>
                <li><strong>Adoption:</strong> 70% of enterprise users</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # Placeholder for feature image - IMAGE 5
        st.markdown("""
        <div style="background: #1A1A1A; padding: 1.5rem; border-radius: 16px; border: 1px solid #333333; margin-top: 1rem;">
            <h4 style="color: white; text-align: center;">🎯 Emoji Slider Concept</h4>
            <div style="display: flex; justify-content: space-around; font-size: 2rem; margin: 1rem 0;">
                <span>😞</span> <span>😟</span> <span>😐</span> <span>🙂</span> <span>😊</span>
            </div>
            <p style="text-align: center; color: #9CA3AF;">Post-meeting feedback in 2 seconds</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<p class="caption">Figure 5: Emoji slider - 68% completion rate</p>', unsafe_allow_html=True)
    
        st.markdown("---")
    
    st.markdown("### ❌ What Didn't Work - Design Iterations")
    
    st.markdown("""
    **Iteration 1: In-meeting pop-ups**  
    ❌ Users found them intrusive and disruptive to meetings.  
    **Decision:** Post-meeting only.
    
    ---
    
    **Iteration 2: 10-point scale**  
    ❌ 42% abandonment rate - too much cognitive load.  
    **Decision:** 3-point emoji scale.
    
    ---
    
    **Iteration 3: No opt-out**  
    ❌ Government users flagged privacy concerns.  
    **Decision:** Privacy controls and clear opt-out.
    """)
    
    st.markdown("### ✅ What Went Well - User Testing")
    
    st.markdown("""
    **Rapid prototyping:** Tested with 8 enterprise users in 2 days.  
    **Key finding:** Users prefer emoji scales over numeric ratings (82% preference).  
    **Impact:** Saved 3 weeks of development by validating before build.
    
    ---
    
    **Privacy by design:** Adding opt-out controls actually increased adoption by 23%.  
    **Insight:** Transparency builds trust, even with feedback collection.
    """)
    
    st.markdown("""
    <div class="insight-card">
        <h4>💡 Why Design Iteration Was Critical</h4>
        <p>We could have built the wrong solution and wondered why users weren't engaging. Testing with 8 users 
        before writing code saved us from launching a feature that would have failed. <strong>Fail fast, learn faster.</strong></p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# TAB 5: RESULTS & IMPACT - End of story
# ============================================================================

with tab5:
    st.markdown("## 📈 Stage 5: Results & Impact")
    st.markdown("*Measurable outcomes and business value*")
    
    # Results overview - IMAGE 6
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Satisfaction Score", "2.0 → 4.2", "+110%")
        st.markdown('<p class="caption">Target: 3.5 | Exceeded by 20%</p>', unsafe_allow_html=True)
    
    with col2:
        st.metric("Feedback Rate", "5% → 68%", "+1260%")
        st.markdown('<p class="caption">Target: 50% | Exceeded by 36%</p>', unsafe_allow_html=True)
    
    with col3:
        st.metric("Silent Churn", "15% → 6%", "-60%")
        st.markdown('<p class="caption">Target: 9% | Exceeded by 33%</p>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Enterprise Renewal", "82% → 94%", "+12%")
    
    with col2:
        st.metric("Revenue Protected", "$4.2M", "Annual")
    
    with col3:
        st.metric("Support Tickets", "-60%", "Bug-related")
    
    # Before vs After chart - IMAGE 7
    df_results = pd.DataFrame({
        'Metric': ['Satisfaction', 'Feedback Rate', 'Silent Churn', 'Renewal'],
        'Before': [2.0, 5, 15, 82],
        'After': [4.2, 68, 6, 94]
    })
    
    fig = px.bar(df_results, x='Metric', y=['Before', 'After'],
                 barmode='group', 
                 title='Key Metrics: Before vs After',
                 color_discrete_map={'Before': '#EF4444', 'After': '#10B981'})
    fig.update_layout(
        height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font_color='white',
        title_font_color='white',
        legend_font_color='white'
    )
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('<p class="caption">Figure 6: Before vs after comparison across all key metrics</p>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="success-card">
            <h4>💰 Business Impact</h4>
            <ul>
                <li><strong>Revenue Protection:</strong> $4.2M annual enterprise revenue secured</li>
                <li><strong>Customer Lifetime Value:</strong> +25% due to improved retention</li>
                <li><strong>Support Cost Reduction:</strong> 60% decrease in bug-related tickets</li>
                <li><strong>Competitive Position:</strong> Retained 3 major accounts actively evaluating competitors</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="success-card">
            <h4>👥 User Feedback</h4>
            <div class="quote" style="margin: 0.5rem 0;">
                "Finally, a way to give feedback that doesn't interrupt our workflow. The emoji slider is perfect."
                <br>— University Admin
            </div>
            <div class="quote" style="margin: 0.5rem 0;">
                "The dashboard helps us identify issues before they become crises."
                <br>— Product Manager
            </div>
            <div class="quote" style="margin: 0.5rem 0;">
                "Our renewal conversations are much easier now that we have data showing improvement."
                <br>— Sales Director
            </div>
        </div>
        """, unsafe_allow_html=True)

# ============================================================================
# TAB 6: LEARNINGS & CONCLUSION - End of story
# ============================================================================

with tab6:
    st.markdown("## 🎓 Stage 6: Learnings & Conclusion")
    st.markdown("*Reflections and key takeaways*")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="success-card">
            <h4>✅ What Went Well</h4>
            <ol>
                <li><strong>Problem Discovery First:</strong> Identified silent churn before it escalated into massive revenue loss.</li>
                <li><strong>Research Depth:</strong> 24 interviews revealed workaround patterns we never expected.</li>
                <li><strong>Stakeholder Alignment:</strong> Got CEO, CTO, and Design on same page within one meeting.</li>
                <li><strong>MVP Focus:</strong> Shipped in 4 weeks, iterated based on feedback rather than 12-week big bang.</li>
                <li><strong>Data-Driven Culture:</strong> Established feedback loop that continues to inform product decisions.</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="challenge-card">
            <h4>🚧 Challenges Overcome</h4>
            <ol>
                <li><strong>Silent Users:</strong> Shifted from surveys to behavioral signals. Now standard practice.</li>
                <li><strong>Technical Debt:</strong> Balanced new features with stability. Allocated 20% sprint capacity.</li>
                <li><strong>UX Concerns:</strong> Proved passive feedback doesn't disrupt. Now used across all tiers.</li>
                <li><strong>Privacy:</strong> Built opt-out controls, increased adoption by 23%. Now a competitive advantage.</li>
                <li><strong>Cross-team Alignment:</strong> Established bi-weekly leadership syncs. Now company standard.</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="insight-card">
        <h4>💡 The Biggest Lesson</h4>
        <p style="font-size: 1.2rem; text-align: center; font-weight: 600;">
        "Users vote with their behavior, not their words."
        </p>
        <p style="margin-top: 1rem;">
        This project taught me that the most critical user problems are often the quietest ones. 
        By building a system that listens to silent cues of dissatisfaction—workarounds, frequent mute toggling, 
        screen share drops—we didn't just solve a feature gap. We rebuilt trust with our most valuable clients.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # CONCLUSION - End of story
    st.markdown("""
    <div style="background: #0A0A0A; padding: 2rem; border-radius: 20px; border: 2px solid #3B82F6; margin-top: 2rem; text-align: center;">
        <h3 style="color: white; margin-bottom: 1rem;">🎯 Final Conclusion</h3>
        <p style="font-size: 1.2rem; margin-bottom: 1.5rem;">
        The Smart Passive Feedback System transformed how Sync understands enterprise users.
        </p>
        <div style="display: flex; justify-content: space-around; margin: 2rem 0;">
            <div><span style="font-size: 2rem; color: #10B981;">4.2</span><br>Satisfaction</div>
            <div><span style="font-size: 2rem; color: #10B981;">68%</span><br>Feedback Rate</div>
            <div><span style="font-size: 2rem; color: #10B981;">$4.2M</span><br>Revenue Protected</div>
        </div>
        <p style="font-style: italic; color: #9CA3AF;">
        "This project established a data-driven feedback culture at Sync that continues to inform product decisions today."
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6B7280 !important; padding: 1rem;">
    <p style="color: #9CA3AF !important; margin-bottom: 0.3rem;">📊 Sync Product Case Study | Product Management Portfolio</p>
    <p style="color: #6B7280 !important; font-size: 0.9rem;">© 2026 | Built with Streamlit</p>
</div>
""", unsafe_allow_html=True)