CareerCompass AI

Project Report

1. Project Overview

CareerCompass AI is a web-based resume analysis and career guidance application developed using Python and Flask. It helps users analyze their resumes, identify technical skills, understand skill gaps and explore suitable career opportunities.

2. Problem Statement

Students and job seekers often find it difficult to identify their existing skills and understand which additional skills are required for their desired careers. CareerCompass AI aims to simplify this process by providing resume analysis and career guidance through a single web application.

3. Objectives

- Analyze uploaded PDF resumes.
- Extract skills from resume content.
- Identify missing skills for selected careers.
- Recommend suitable career paths.
- Generate personalized learning roadmaps.
- Track learning progress.
- Provide resume scoring and improvement suggestions.

4. Technologies Used

Technology| Purpose
Python| Backend programming
Flask| Web application framework
HTML| Web page structure
CSS| Styling and layout
JavaScript| Interactive features
PyMuPDF| PDF text extraction
Chart.js| Dashboard charts

5. Main Features

1. Resume Upload: Upload a PDF resume for analysis.
2. Skill Extraction: Identify predefined technical and soft skills from resume content.
3. Skill Gap Analysis: Compare existing skills with career requirements.
4. Career Recommendations: Suggest suitable career roles based on matching skills.
5. Learning Roadmap: Provide learning topics and resources for missing skills.
6. Progress Tracking: Track completed learning activities.
7. Dashboard: Display skills, career matches and readiness information.
8. Resume Score: Calculate an indicative score and provide improvement suggestions.
9. Download Report: Download the resume analysis report.

6. System Workflow

1. User uploads a PDF resume.
2. The application extracts text from the PDF.
3. Python identifies skills using predefined keywords and regular expressions.
4. Extracted skills are compared with predefined career skill requirements.
5. The application displays career recommendations and missing skills.
6. A learning roadmap is generated.
7. The dashboard displays the analysis results.

7. System Requirements

Hardware Requirements

- Laptop or desktop computer
- Minimum 4 GB RAM
- Internet connection

Software Requirements

- Windows 11
- Python
- Visual Studio Code
- Flask
- Web browser

8. Screenshots

Home Page

"Home Page" (../screenshots/home.png)

Dashboard

"Dashboard" (../screenshots/dashboard.png)

Resume Analysis

"Resume Analysis" (../screenshots/resume_analysis.png)

Skill Gap Analysis

"Skill Gap" (../screenshots/skill_gap.png)

Career Recommendations

"Career Recommendations" (../screenshots/career_recommendations.png)

Learning Roadmap

"Learning Roadmap" (../screenshots/learning_roadmap.png)

9. Implementation Details

The application is developed using Flask for backend processing and HTML, CSS and JavaScript for the frontend. PyMuPDF extracts text from uploaded PDF resumes. Python regular expressions identify skills, while predefined career skill lists are used to calculate career matches and missing skills.

The resume score is calculated using predefined rules based on skills, resume sections, contact information and content length.

10. Results

CareerCompass AI successfully performs PDF resume analysis, skill extraction, skill gap identification, career recommendations and learning roadmap generation. It also provides an interactive dashboard, learning progress tracking and a downloadable analysis report.

11. Future Enhancements

- Integrate machine learning models for improved career recommendations.
- Support additional resume file formats.
- Add more career categories.
- Improve resume analysis accuracy.
- Integrate job and internship recommendations.

12. Conclusion

CareerCompass AI provides a simple platform for resume analysis and career guidance. It helps users understand their skills, identify areas for improvement and explore suitable career opportunities. This project demonstrates the practical application of Python, Flask and web development technologies.

13. References

- Python Documentation – https://docs.python.org/3/
- Flask Documentation – https://flask.palletsprojects.com/
- PyMuPDF Documentation – https://pymupdf.readthedocs.io/
- Chart.js Documentation – https://www.chartjs.org/docs/
- W3Schools – https://www.w3schools.com/