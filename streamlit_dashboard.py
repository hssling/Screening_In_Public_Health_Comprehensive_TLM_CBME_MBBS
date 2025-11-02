#!/usr/bin/env python3
"""
Screening Tests Streamlit Dashboard
Interactive web dashboard for screening tests education and data visualization

Author: Dr Siddalingaiah H S, Professor, Community Medicine
Shridevi Institute of Medical Sciences and Research Hospital, Tumkur
Email: hssling@yahoo.com
Phone: 8941087719

Run with: streamlit run streamlit_dashboard.py
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Set page configuration
st.set_page_config(
    page_title="Screening Tests Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5em;
        color: #007bff;
        text-align: center;
        margin-bottom: 30px;
        font-weight: bold;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .metric-value {
        font-size: 2em;
        font-weight: bold;
        margin: 10px 0;
    }
    .metric-label {
        font-size: 1.1em;
        opacity: 0.9;
    }
    .author-info {
        background: #f8f9fa;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #007bff;
        margin: 20px 0;
    }
    .sidebar-header {
        color: #007bff;
        font-size: 1.3em;
        font-weight: bold;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Author information
AUTHOR_INFO = {
    "name": "Dr Siddalingaiah H S",
    "designation": "Professor, Community Medicine",
    "institution": "Shridevi Institute of Medical Sciences and Research Hospital, Tumkur",
    "email": "hssling@yahoo.com",
    "phone": "8941087719"
}

# Load sample data
@st.cache_data
def load_screening_data():
    """Load sample screening performance data"""
    data = {
        'Test_Type': ['Mammography', 'Pap Smear', 'FOBT/FIT', 'PSA Test', 'LDCT', 'Blood Pressure', 'Fasting Glucose'],
        'Sensitivity': [85, 78, 72, 65, 88, 95, 85],
        'Specificity': [90, 92, 94, 85, 92, 85, 90],
        'PPV_1pct': [7.7, 13.2, 11.1, 2.4, 6.5, 15, 8.1],
        'PPV_10pct': [45, 59, 56, 19, 41, 60, 47],
        'Clinical_Use': ['Population', 'Population', 'Population', 'Selective', 'High-risk', 'Universal', 'Targeted']
    }
    return pd.DataFrame(data)

@st.cache_data
def load_coverage_data():
    """Load screening coverage data"""
    coverage_data = {
        'Cancer_Type': ['Breast', 'Cervical', 'Colorectal', 'Lung', 'Prostate'],
        'Coverage_Percentage': [78, 65, 58, 42, 35],
        'Target_Coverage': [80, 70, 60, 50, 40]
    }
    return pd.DataFrame(coverage_data)

def create_sensitivity_specificity_plot():
    """Create sensitivity vs specificity scatter plot"""
    df = load_screening_data()

    fig = px.scatter(df, x='Specificity', y='Sensitivity',
                    size='PPV_10pct', color='Test_Type',
                    hover_name='Test_Type',
                    title='Sensitivity vs Specificity by Test Type',
                    labels={'Specificity': 'Specificity (%)',
                           'Sensitivity': 'Sensitivity (%)'})

    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        font=dict(size=12)
    )

    return fig

def create_coverage_bar_chart():
    """Create screening coverage bar chart"""
    df = load_coverage_data()

    fig = go.Figure()

    # Actual coverage
    fig.add_trace(go.Bar(
        name='Current Coverage',
        x=df['Cancer_Type'],
        y=df['Coverage_Percentage'],
        marker_color='#007bff',
        text=df['Coverage_Percentage'].astype(str) + '%',
        textposition='auto'
    ))

    # Target coverage
    fig.add_trace(go.Bar(
        name='Target Coverage',
        x=df['Cancer_Type'],
        y=df['Target_Coverage'],
        marker_color='#28a745',
        text=df['Target_Coverage'].astype(str) + '%',
        textposition='auto'
    ))

    fig.update_layout(
        title='Screening Coverage by Cancer Type',
        xaxis_title='Cancer Type',
        yaxis_title='Coverage (%)',
        barmode='group',
        plot_bgcolor='white',
        paper_bgcolor='white'
    )

    return fig

def create_ppv_comparison():
    """Create PPV comparison chart"""
    df = load_screening_data()

    fig = px.bar(df, x='Test_Type', y=['PPV_1pct', 'PPV_10pct'],
                title='Positive Predictive Value by Disease Prevalence',
                labels={'value': 'PPV (%)', 'variable': 'Prevalence'},
                barmode='group')

    fig.update_layout(
        plot_bgcolor='white',
        paper_bgcolor='white',
        xaxis_title='Test Type',
        showlegend=True
    )

    # Update legend labels
    fig.data[0].name = '1% Prevalence'
    fig.data[1].name = '10% Prevalence'

    return fig

def main():
    """Main dashboard function"""

    # Header
    st.markdown('<div class="main-header">🏥 Screening Tests Interactive Dashboard</div>', unsafe_allow_html=True)

    # Author information
    with st.sidebar:
        st.markdown('<div class="sidebar-header">👨‍⚕️ About the Author</div>', unsafe_allow_html=True)
        st.markdown(f"""
        **{AUTHOR_INFO['name']}**
        *{AUTHOR_INFO['designation']}*

        📍 {AUTHOR_INFO['institution']}

        📧 {AUTHOR_INFO['email']}
        📱 {AUTHOR_INFO['phone']}
        """)

        st.markdown("---")
        st.markdown("### 🧭 Navigation")
        page = st.radio("Select Dashboard Section:",
                       ["Overview", "Test Performance", "Coverage Analysis", "Educational Resources"])

    # Main content based on selection
    if page == "Overview":
        st.header("📊 Dashboard Overview")

        # Key metrics
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">Total Tests</div>
                <div class="metric-value">7</div>
                <div class="metric-description">Screening modalities</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">Avg Sensitivity</div>
                <div class="metric-value">81%</div>
                <div class="metric-description">Across all tests</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">Avg Coverage</div>
                <div class="metric-value">56%</div>
                <div class="metric-description">Population screened</div>
            </div>
            """, unsafe_allow_html=True)

        with col4:
            st.markdown("""
            <div class="metric-card">
                <div class="metric-label">Learning Modules</div>
                <div class="metric-value">8</div>
                <div class="metric-description">Comprehensive content</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Overview charts
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🔬 Test Performance Overview")
            fig1 = create_sensitivity_specificity_plot()
            st.plotly_chart(fig1, use_container_width=True)

        with col2:
            st.subheader("📈 Screening Coverage")
            fig2 = create_coverage_bar_chart()
            st.plotly_chart(fig2, use_container_width=True)

    elif page == "Test Performance":
        st.header("🧪 Screening Test Performance Analysis")

        # Test selection
        df = load_screening_data()
        selected_test = st.selectbox("Select a screening test to analyze:",
                                   df['Test_Type'].tolist())

        test_data = df[df['Test_Type'] == selected_test].iloc[0]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Sensitivity", f"{test_data['Sensitivity']}%")
        with col2:
            st.metric("Specificity", f"{test_data['Specificity']}%")
        with col3:
            st.metric("Clinical Use", test_data['Clinical_Use'])

        st.markdown("---")

        # PPV comparison
        st.subheader("Positive Predictive Value by Disease Prevalence")
        fig = create_ppv_comparison()
        st.plotly_chart(fig, use_container_width=True)

        # Detailed table
        st.subheader("Complete Test Performance Data")
        st.dataframe(df, use_container_width=True)

    elif page == "Coverage Analysis":
        st.header("📊 Screening Coverage Analysis")

        df = load_coverage_data()

        # Coverage visualization
        fig = create_coverage_bar_chart()
        st.plotly_chart(fig, use_container_width=True)

        # Coverage gaps analysis
        st.subheader("Coverage Gaps Analysis")
        df['Gap'] = df['Target_Coverage'] - df['Coverage_Percentage']

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Largest Gap", f"{df['Gap'].max()}%",
                     f"{df.loc[df['Gap'].idxmax(), 'Cancer_Type']}")

        with col2:
            st.metric("Average Gap", f"{df['Gap'].mean():.1f}%")

        # Detailed coverage table
        st.subheader("Detailed Coverage Data")
        st.dataframe(df, use_container_width=True)

    elif page == "Educational Resources":
        st.header("📚 Educational Resources")

        st.markdown("""
        ### 🏥 Learning Modules Available:
        1. **Introduction to Screening** - Basic concepts and definitions
        2. **Principles of Screening** - Sensitivity, specificity, ROC curves
        3. **Types of Screening Tests** - Laboratory, imaging, questionnaires
        4. **Criteria for Effective Screening** - Wilson & Jungner framework
        5. **Implementation Steps** - Program planning and execution
        6. **Clinical Applications** - Cancer, CVD, infectious diseases
        7. **Program Evaluation** - Study designs and cost-benefit analysis
        8. **Future Directions** - AI, personalized screening

        ### 🛠️ Interactive Resources:
        - **MCQ Quiz**: Test your knowledge with 15 questions
        - **Performance Dashboard**: Real-time screening metrics
        - **Google Forms Script**: Automated quiz creation
        - **Video Scripts**: Educational content production guides

        ### 📊 Data Resources:
        - **CSV Tables**: Screening test performance data
        - **Visual Assets**: Charts and diagrams specifications
        - **PPTX Generator**: Python script for presentations
        """)

        # Links to resources
        st.markdown("### 🔗 Access Resources:")
        col1, col2 = st.columns(2)

        with col1:
            if st.button("📄 Open HTML Index"):
                st.info("Open `index/screening_module_index.html` in your browser")

            if st.button("🎯 Take Quiz"):
                st.info("Open `interactive/screening_quiz.html` in your browser")

        with col2:
            if st.button("📊 View Dashboard"):
                st.info("Open `dashboards/screening_dashboard.html` in your browser")

            if st.button("📺 Video Scripts"):
                st.info("Check `video/` folder for educational video scripts")

    # Footer
    st.markdown("---")
    st.markdown(f"""
    <div class="author-info">
        <strong>Created by:</strong> {AUTHOR_INFO['name']}, {AUTHOR_INFO['designation']}<br>
        <strong>Institution:</strong> {AUTHOR_INFO['institution']}<br>
        <strong>Contact:</strong> {AUTHOR_INFO['email']} | {AUTHOR_INFO['phone']}<br>
        <strong>Date:</strong> {datetime.now().strftime('%B %d, %Y')}
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
