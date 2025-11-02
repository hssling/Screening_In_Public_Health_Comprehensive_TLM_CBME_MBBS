# Screening Tests in Public Health: Comprehensive Teaching Learning Module (CBME)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)

A comprehensive teaching and learning resource on screening tests for MBBS 3rd year students, designed according to Competency-Based Medical Education (CBME) guidelines.

## 👨‍⚕️ Author

**Dr Siddalingaiah H S**  
Professor, Community Medicine  
Shridevi Institute of Medical Sciences and Research Hospital, Tumkur  
📧 hssling@yahoo.com  
📱 8941087719

## 📋 Table of Contents

- [Overview](#overview)
- [Learning Objectives](#learning-objectives)
- [Module Structure](#module-structure)
- [Interactive Resources](#interactive-resources)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [Repository Structure](#repository-structure)
- [Contributing](#contributing)
- [License](#license)
- [Citation](#citation)

## 🎯 Overview

This comprehensive module covers all aspects of screening tests in public health, from basic principles to advanced applications. Designed for MBBS 3rd year students following CBME guidelines, it includes:

- **8 Detailed Learning Modules** covering theory and practice
- **Interactive Web Dashboard** for data visualization
- **Automated Assessment Tools** with Google Forms integration
- **Professional Presentations** with embedded visuals
- **Video Production Scripts** for educational content
- **Comprehensive Resource Library** with references

## 🎓 Learning Objectives

By the end of this module, students will be able to:

- Define screening and distinguish it from diagnosis and case-finding
- Understand principles of screening test performance (sensitivity, specificity, predictive values)
- Classify different types of screening tests and their applications
- Apply Wilson and Jungner criteria for screening program evaluation
- Describe steps in screening program implementation and management
- Evaluate screening applications in cancer, cardiovascular, and infectious diseases
- Understand ethical, economic, and practical considerations in screening
- Discuss future directions including AI and personalized screening

## 📚 Module Structure

### Core Learning Modules
1. **Introduction to Screening** - Basic concepts, definitions, historical development
2. **Principles of Screening** - Sensitivity, specificity, ROC curves, evaluation biases
3. **Types of Screening Tests** - Laboratory, imaging, physical examination, genetic screening
4. **Criteria for Effective Screening** - Wilson & Jungner framework, modern updates
5. **Implementation Steps** - Planning, pilot testing, scaling, quality assurance
6. **Clinical Applications** - Cancer, CVD, diabetes, infectious diseases screening
7. **Program Evaluation** - Study designs, cost-benefit analysis, ethical considerations
8. **Future Directions** - AI, personalized screening, digital health innovations

### Interactive Resources
- **Streamlit Dashboard** - Interactive data visualization and analysis
- **HTML Quiz** - 15-question MCQ assessment with explanations
- **Performance Dashboard** - Real-time screening metrics monitoring
- **Google Forms Script** - Automated quiz creation and grading

### Visual & Media Assets
- **PPTX Generator** - Python script creating professional presentations
- **PNG Visualizations** - Charts, diagrams, and infographics
- **Video Scripts** - Production-ready educational content scripts
- **Data Tables** - CSV datasets for analysis and research

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7+
- Git
- Web browser

### Clone Repository
```bash
git clone https://github.com/hssling/Screening_In_Public_Health_Comprehensive_TLM_CBME.git
cd Screening_In_Public_Health_Comprehensive_TLM_CBME
```

### Install Dependencies
```bash
# For PPTX generation
pip install python-pptx matplotlib numpy pandas

# For Streamlit dashboard
pip install streamlit plotly pandas numpy
```

### Generate Visual Assets
```bash
# Generate PNG charts and PPTX presentation
python pptx/create_screening_pptx.py
```

### Run Streamlit Dashboard
```bash
streamlit run streamlit_dashboard.py
```

## 💻 Usage

### For Students
1. **Start Here**: Open `index/screening_module_index.html` in your browser
2. **Read Modules**: Navigate through the 8 learning modules in `modules/`
3. **Interactive Learning**: Use the Streamlit dashboard for data exploration
4. **Take Assessment**: Complete the quiz in `interactive/screening_quiz.html`
5. **View Presentations**: Access PPTX slides for visual learning

### For Educators
1. **Lecture Preparation**: Use PPTX presentations for classroom teaching
2. **Assessment Tools**: Deploy Google Forms quizzes for student evaluation
3. **Resource Library**: Access all materials for curriculum development
4. **Customization**: Modify Python scripts for specific teaching needs

### For Researchers
1. **Data Analysis**: Use CSV datasets for screening research
2. **Visualization Tools**: Generate custom charts with provided scripts
3. **Reference Library**: Access comprehensive bibliography
4. **Methodology Examples**: Study implementation frameworks

## 📁 Repository Structure

```
Screening_In_Public_Health_Comprehensive_TLM_CBME/
├── 📄 README.md                     # This file
├── 📄 .gitignore                    # Git ignore rules
├── 📄 outline.md                    # Module overview with author info
├── 📂 modules/                      # 8 learning modules (Markdown)
├── 📂 visualizations/               # Charts, diagrams, PNG specs
├── 📂 interactive/                  # HTML quiz and resources
├── 📂 dashboards/                   # Performance monitoring dashboard
├── 📂 quiz/                         # Google Forms automation script
├── 📂 video/                        # Educational video production scripts
├── 📂 tables/                       # CSV data tables for analysis
├── 📂 compiled/                     # Complete HTML compilation
├── 📂 pptx/                         # PowerPoint generation system
├── 📄 streamlit_dashboard.py        # Interactive web dashboard
├── 📂 index/                        # HTML navigation index
└── 📄 RUN_PPTX_INSTRUCTIONS.md      # Setup and usage guide
```

## 🛠️ Key Features

### 📊 Interactive Dashboard
- Real-time screening metrics visualization
- Test performance analysis tools
- Coverage gap analysis
- Educational resource navigation

### 🎯 Assessment System
- 15-question MCQ quiz with instant feedback
- Google Forms integration for automated grading
- Performance tracking and analytics
- Customizable question banks

### 📈 Visual Learning
- Professional matplotlib-generated charts
- Interactive Plotly visualizations
- ASCII art diagrams for easy reproduction
- PPTX slides with embedded graphics

### 🔬 Research Resources
- Comprehensive reference library
- Raw data in CSV format
- Statistical analysis tools
- Evidence-based content with citations

## 🤝 Contributing

We welcome contributions to improve this educational resource:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Contribution Guidelines
- Maintain CBME alignment for medical education
- Ensure evidence-based content with references
- Test interactive components thoroughly
- Follow Python PEP 8 style guidelines
- Update documentation for new features

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📖 Citation

If you use this resource in your teaching or research, please cite:

```bibtex
@misc{screening_tlm_cbme_2025,
  title={Screening Tests in Public Health: Comprehensive Teaching Learning Module (CBME)},
  author={Siddalingaiah H S},
  year={2025},
  publisher={GitHub},
  url={https://github.com/hssling/Screening_In_Public_Health_Comprehensive_TLM_CBME}
}
```

## 🙏 Acknowledgments

- **CBME Framework** - Competency-Based Medical Education guidelines
- **WHO Guidelines** - World Health Organization screening recommendations
- **Open Source Community** - Python, Streamlit, and visualization libraries
- **Medical Education Community** - Peer review and feedback

## 📞 Contact

**Dr Siddalingaiah H S**  
Professor, Community Medicine  
Shridevi Institute of Medical Sciences and Research Hospital  
Tumkur, Karnataka, India  

📧 **Email**: hssling@yahoo.com  
📱 **Phone**: 8941087719  
🐙 **GitHub**: [hssling](https://github.com/hssling)

---

**🏥 Advancing Medical Education Through Technology and Evidence-Based Learning 🏥**
