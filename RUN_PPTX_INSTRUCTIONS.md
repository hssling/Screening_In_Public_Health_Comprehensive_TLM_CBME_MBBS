# Instructions to Run PPTX Python Script

## 🚀 Generate PNG Visuals and PPTX Presentation

### Prerequisites
Ensure you have Python 3.7+ installed on your system.

### Step 1: Install Required Packages
```bash
pip install python-pptx matplotlib numpy pandas
```

### Step 2: Navigate to the Project Directory
```bash
cd "D:\AI Book and Content Writer\Screening tests"
```

### Step 3: Run the PPTX Generation Script
```bash
python pptx/create_screening_pptx.py
```

## 📁 Files Generated

### PNG Visual Assets (in project root):
- `2x2_table.png` - Sensitivity/specificity matrix visualization (800x600px)
- `roc_curve.png` - ROC curve with AUC calculation (800x600px)
- `screening_coverage_bar.png` - Cancer screening coverage bar chart (1000x600px)
- `test_outcomes_pie.png` - Test outcomes distribution pie chart (800x800px)

### PowerPoint Presentation:
- `screening_tests_comprehensive_presentation.pptx` - Complete 25+ slide presentation

## 📊 PPTX Presentation Contents

The generated PPTX includes:

### Slide Structure:
1. **Title Slide** - Professional blue theme
2. **Learning Objectives** - 8 key objectives
3. **Module Overview** - All 8 modules
4. **Core Concepts** - Screening definitions, sensitivity/specificity
5. **Visual Slides** - Embedded PNG charts and tables
6. **Clinical Applications** - Cancer, CVD, infectious diseases
7. **Implementation** - Program phases and evaluation
8. **Future Directions** - AI, personalized screening
9. **Case Studies** - Real-world examples
10. **References** - Key sources

### Embedded Visuals:
- **Slide 7**: 2x2 contingency table (matplotlib-generated PNG)
- **Slide 8**: ROC curve visualization (matplotlib-generated PNG)
- **Additional slides**: Bar charts, pie charts, and data visualizations

## 🎨 Visual Specifications

### Color Scheme:
- Primary Blue: #007bff (professional medical theme)
- Accent Colors: Green (#28a745), Red (#dc3545), Yellow (#ffc107)
- Background: White with subtle gradients

### Typography:
- Title Font: Arial Bold, 32-44pt
- Body Font: Arial Regular, 18-24pt
- Captions: Arial Regular, 14pt

### Dimensions:
- Slide Size: 16:9 (10" x 7.5")
- Charts: High-resolution PNG (300 DPI)
- Professional medical presentation standards

## 🔧 Troubleshooting

### Common Issues:

**ModuleNotFoundError:**
```bash
pip install --upgrade python-pptx matplotlib numpy pandas
```

**Permission Error:**
- Run command prompt as administrator
- Or use virtual environment

**Import Error:**
- Ensure Python 3.7+ is being used
- Check package versions

### Alternative Execution:
```bash
# Using Python executable directly
/path/to/python.exe pptx/create_screening_pptx.py

# Using virtual environment
python -m venv screening_env
screening_env\Scripts\activate
pip install python-pptx matplotlib numpy pandas
python pptx/create_screening_pptx.py
```

## ✅ Verification

After successful execution, you should see:
1. **4 PNG files** in the project root directory
2. **1 PPTX file** (`screening_tests_comprehensive_presentation.pptx`)
3. **Console output** showing generation progress

## 📋 Expected Output

```
Generating comprehensive screening tests presentation...
Presentation saved as: screening_tests_comprehensive_presentation.pptx

Presentation includes:
- 25+ slides with comprehensive content
- Embedded visualizations and charts
- Professional styling and formatting
- All key concepts and modules covered
```

## 🎯 Next Steps

1. **Open the PPTX** in PowerPoint to review the presentation
2. **Use PNG files** for other documents or presentations
3. **Customize** the Python script for specific needs
4. **Share** the generated files with your team

The PPTX presentation is now ready for medical education use! 🎓📊
