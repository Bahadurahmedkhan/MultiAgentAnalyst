# Multi-Agent AI Competition System

An intelligent, automated student competition and vetting system powered by CrewAI that orchestrates multiple AI agents to manage the entire competition lifecycle - from quiz generation to video analysis and final ranking.

## 🎯 Overview

This system demonstrates advanced multi-agent AI orchestration by automating a complete student competition workflow. It uses 8 specialized AI agents working in coordination to:

1. **Generate comprehensive quizzes** based on any topic
2. **Grade student submissions** and identify top performers  
3. **Manage student outreach** with personalized communications
4. **Analyze video submissions** using YouTube transcript extraction
5. **Score content** based on configurable rubrics
6. **Generate final rankings** and comprehensive reports

## 🏗️ System Architecture

### Multi-Agent Workflow

```
Competition Manager (Orchestrator)
├── Quiz Generator → Quiz Grader → Data Sorter
├── Outreach Specialist (Email Management)
├── Admin Interactor (Human-in-the-Loop)
├── Transcription Agent (YouTube Processing)
└── Video Scorer (Content Analysis)
```

### Key Components

- **8 Specialized AI Agents** with distinct roles and capabilities
- **Custom Tools** for database, email, and YouTube integration
- **SQLite Database** for persistent data management
- **Configurable Scoring** with admin-defined rubrics
- **Email Automation** for student communications
- **YouTube Integration** for video transcript extraction

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- OpenAI API Key
- Email credentials (Gmail recommended)

### Installation

```bash
# Clone the repository
git clone https://github.com/Bahadurahmedkhan/MultiAgentAnalyst.git
cd MultiAgentAnalyst

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp env_example.txt .env
# Edit .env with your actual API keys and email settings
```

### Configuration

Create a `.env` file with the following variables:

```env
OPENAI_API_KEY=your_openai_api_key_here
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
DEMO_MODE=true
```

### Running the System

```bash
# Run the complete competition workflow
python src/main.py

# Or run individual components
python demo_step_0_3.py  # Demo with sample data
```

## 🤖 Agent Specifications

### 1. Competition Manager
- **Role**: Orchestrator and Final Report Generator
- **Capabilities**: Workflow coordination, final ranking compilation
- **Tools**: None (orchestrates other agents)

### 2. Quiz Generator  
- **Role**: Content Creator and Quiz Master
- **Capabilities**: Generate comprehensive 5-question quizzes
- **Tools**: None (pure content generation)

### 3. Quiz Grader
- **Role**: Student Quiz Scorer and Data Processor  
- **Capabilities**: Score submissions, update database
- **Tools**: Database update functions

### 4. Data Sorter
- **Role**: Top Candidate Selector and Data Analyst
- **Capabilities**: Identify top 10 students, prepare rankings
- **Tools**: Database query functions

### 5. Outreach Specialist
- **Role**: Top Candidate Communicator
- **Capabilities**: Draft and send professional emails
- **Tools**: Email automation system

### 6. Admin Interactor
- **Role**: Competition Rule Setter and Validator
- **Capabilities**: Human-in-the-loop interface for scoring criteria
- **Tools**: Admin interface functions

### 7. Transcription Agent
- **Role**: Video Content Extractor
- **Capabilities**: Extract YouTube video transcripts
- **Tools**: YouTube API integration

### 8. Video Scorer
- **Role**: Video Content Scorer and Ranker
- **Capabilities**: Analyze transcripts against rubrics, assign scores
- **Tools**: Database update functions

## 🛠️ Custom Tools

### Database Tool
- Student management and competition tracking
- Quiz submission handling
- Video score management
- Leaderboard generation

### Email Tool  
- Automated student communications
- Personalized outreach messages
- Competition notifications

### YouTube Tool
- Video transcript extraction
- Content analysis preparation
- URL validation and processing

## 📊 Database Schema

```sql
-- Students table
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    quiz_score REAL DEFAULT 0,
    video_score REAL DEFAULT 0,
    total_score REAL DEFAULT 0,
    video_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Additional tables for quizzes, submissions, and competition phases
```

## 🎮 Competition Workflow

### Phase 1: Quiz Generation & Grading
1. **Quiz Generation**: AI creates comprehensive quiz questions
2. **Student Participation**: Students complete the quiz
3. **Automated Grading**: AI scores all submissions
4. **Top 10 Selection**: System identifies highest performers

### Phase 2: Student Outreach
1. **Email Generation**: AI drafts personalized communications
2. **Video Instructions**: Students receive submission guidelines
3. **Response Collection**: Students provide YouTube video links

### Phase 3: Video Analysis
1. **Admin Configuration**: Human sets scoring criteria
2. **Transcript Extraction**: AI processes YouTube videos
3. **Content Analysis**: AI scores based on multiple criteria
4. **Final Ranking**: Combined quiz and video scores

## ⚙️ Configuration Options

### Scoring Weights
```python
# Configurable in admin settings
VIDEO_ANALYSIS_WEIGHTS = {
    'technical_depth': 0.30,
    'communication_skills': 0.20,
    'creativity': 0.20,
    'presentation_quality': 0.30
}

FINAL_RANKING_WEIGHTS = {
    'quiz_score': 0.40,
    'video_score': 0.60
}
```

### Email Templates
Customizable email templates for different competition phases:
- Initial outreach
- Submission reminders  
- Results notifications

## 📈 Sample Output

```
🏆 Final Competition Rankings:
----------------------------------------
 1. Alice Johnson - 95.5 points
    Quiz: 85 | Video: 98
 2. Bob Smith - 92.3 points  
    Quiz: 90 | Video: 93
 3. Carol Davis - 88.7 points
    Quiz: 88 | Video: 89
...
```

## 🔧 Advanced Features

### Human-in-the-Loop Integration
- Admin interface for scoring criteria
- Dynamic rubric configuration
- Real-time competition monitoring

### Extensible Architecture
- Easy addition of new agents
- Custom tool development
- Flexible workflow configuration

### Comprehensive Logging
- Detailed agent interactions
- Database operation tracking
- Error handling and debugging

## 🚨 Security Considerations

- **API Key Protection**: All sensitive keys stored in environment variables
- **Database Security**: SQLite with proper access controls
- **Email Security**: App-specific passwords for email authentication
- **Input Validation**: Comprehensive validation for all user inputs

## 📝 Development

### Adding New Agents
1. Define agent in `src/agents.py`
2. Create corresponding tasks in `src/tasks.py`
3. Update workflow in `src/main.py`

### Custom Tools
1. Implement tool class in `src/tools.py`
2. Register with appropriate agents
3. Test integration thoroughly

### Database Extensions
1. Modify schema in `src/database.py`
2. Update migration scripts
3. Test with existing data

## 🤝 Contributing

This project demonstrates advanced multi-agent AI orchestration. Contributions are welcome in:

- **Agent Optimization**: Improving individual agent performance
- **Tool Development**: Creating new specialized tools
- **Workflow Enhancement**: Optimizing agent coordination
- **UI/UX**: Building admin interfaces and dashboards

## 📄 License

This project is part of the AdvancedAgents workspace and follows the same licensing terms.

## 🔗 Repository

[GitHub Repository](https://github.com/Bahadurahmedkhan/MultiAgentAnalyst)

## 📞 Support

For questions, issues, or contributions, please:
1. Check the existing issues on GitHub
2. Create a new issue with detailed description
3. Follow the contribution guidelines

---

**Built with ❤️ using CrewAI, OpenAI, and advanced multi-agent orchestration**