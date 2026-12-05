CareerCompass AI

Resume Analysis and Career Guidance System

1.About the Project

CareerCompass AI is an individual web-based project developed using Python and Flask. It analyzes uploaded PDF resumes, extracts skills, identifies skill gaps, recommends suitable career paths, and generates personalized learning roadmaps.

The application helps students and job seekers understand their existing skills and identify areas for improvement.

2.Features

- Resume Upload: Upload PDF resumes for analysis.
- Skill Extraction: Automatically identify skills from resume content.
- Skill Gap Analysis: Identify missing skills for selected career roles.
- Career Recommendations: Suggest suitable career paths based on skill matching.
- Learning Roadmap: Generate learning topics and resources.
- Progress Tracker: Track completed learning activities.
- User Profile: View profile information.
- Dashboard: Display career matching information and analysis statistics.
- Resume Score: Calculate an indicative resume score and provide suggestions.
- Download Report: Download the resume analysis report.

3.Technologies Used

Technology| Purpose
Python| Backend programming
Flask| Web framework
HTML| Page structure
CSS| Page styling
JavaScript| Interactive functionality
PyMuPDF| PDF text extraction
Chart.js| Dashboard charts

4.Project Structure

CareerCompassAI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
├── static/
│   ├── css/
│   └── js/
│
├── documentation/
│   ├── project_report.md
│   ├── project_documentation.md
│   ├── flowchart.md
│   └── ppt_content.md
│
└── screenshots/

5. Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the Project Folder

cd CareerCompassAI

3. Create a Virtual Environment

python -m venv .venv

4. Activate the Virtual Environment

Windows:

.venv\Scripts\activate

5. Install Dependencies

pip install -r requirements.txt

6. Run the Application

python app.py

7. Open in Browser

http://127.0.0.1:5000

6.Project Objective

To develop a web-based application that helps students analyze their resumes, understand their existing skills, identify missing skills, and explore suitable career opportunities.

7.Working Method

The application uses PyMuPDF to extract text from PDF resumes, Python regular expressions to identify predefined skills, and predefined career skill requirements to calculate career matches and missing skills.

8.Future Enhancements

- Machine learning-based career recommendations.
- Support for additional resume formats.
- More career categories.
- Improved resume analysis.
- Job and internship recommendations.

9.Documentation

Detailed project information, system design, workflow and implementation details are available in the "documentation" folder.

10.Screenshots

Application screenshots are available in the "screenshots" folder.

11.Project Type

Individual Project

12.Author

CSE Data Science Student