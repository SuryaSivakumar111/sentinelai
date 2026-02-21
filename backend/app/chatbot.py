"""
SentinelAI Chatbot
Conversational interface for AI governance insights
"""
import re
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.models import AuditResult
import pandas as pd


class SentinelChatbot:
    """Intelligent chatbot for SentinelAI auditing system"""
    
    def __init__(self, db: Session):
        self.db = db
        self.context = []  # Conversation history
        
    def process_query(self, user_message: str) -> Dict[str, Any]:
        """Process user query and return response"""
        user_message_lower = user_message.lower().strip()
        
        # Add to conversation context
        self.context.append({"role": "user", "message": user_message})
        
        # Intent detection
        intent = self._detect_intent(user_message_lower)
        
        # Route to appropriate handler
        response = self._route_intent(intent, user_message_lower)
        
        # Add to context
        self.context.append({"role": "assistant", "message": response["message"]})
        
        return response
    
    def _detect_intent(self, message: str) -> str:
        """Detect user intent from message"""
        
        # About/Overview queries
        if any(word in message for word in ["about", "overview", "what does this do", "what is sentinelai", "about this website", "tell me about"]):
            return "get_overview"
        
        # Workflow queries
        if any(word in message for word in ["workflow", "work flow", "how does it work", "process", "step by step", "how it works"]):
            return "get_workflow"
        
        # Problem statement
        if any(word in message for word in ["problem", "challenge", "issue", "why build", "why needed", "problem statement"]):
            return "get_problem_statement"
        
        # Solution queries
        if any(word in message for word in ["solution", "how solve", "approach", "methodology", "what does it solve"]):
            return "get_solution"
        
        # Architecture queries
        if any(word in message for word in ["architecture", "technical stack", "tech stack", "components", "how built"]):
            return "get_architecture"
        
        # Features queries
        if any(word in message for word in ["features", "capabilities", "what can it do", "functionality"]):
            return "get_features"
        
        # Risk score queries
        if any(word in message for word in ["risk score", "overall score", "total score", "risk level"]):
            return "get_risk_score"
        
        # Bias queries
        if any(word in message for word in ["bias", "discrimination", "disparate impact", "fairness", "unfair"]):
            return "get_bias_info"
        
        # Drift queries
        if any(word in message for word in ["drift", "distribution shift", "model decay", "accuracy drop"]):
            return "get_drift_info"
        
        # Explainability queries
        if any(word in message for word in ["explain", "transparency", "black box", "interpretability", "why"]):
            return "get_explainability_info"
        
        # Recommendations
        if any(word in message for word in ["recommend", "fix", "improve", "solve", "action", "what should i do"]):
            return "get_recommendations"
        
        # Dataset comparison
        if any(word in message for word in ["compare", "comparison", "difference", "versus", "vs"]):
            return "compare_datasets"
        
        # Historical trends
        if any(word in message for word in ["trend", "history", "historical", "over time", "past", "previous"]):
            return "get_trends"
        
        # Compliance
        if any(word in message for word in ["compliance", "compliant", "regulation", "legal", "law", "eu ai act", "nyc"]):
            return "get_compliance"
        
        # Help/Education
        if any(word in message for word in ["what is", "define", "explain", "help", "how does"]):
            return "get_education"
        
        # Generate report
        if any(word in message for word in ["report", "pdf", "generate", "export", "download"]):
            return "generate_report"
        
        # Default: general info
        return "general_info"
    
    def _route_intent(self, intent: str, message: str) -> Dict[str, Any]:
        """Route to appropriate handler based on intent"""
        
        handlers = {
            "get_overview": self._handle_overview,
            "get_workflow": self._handle_workflow,
            "get_problem_statement": self._handle_problem_statement,
            "get_solution": self._handle_solution,
            "get_architecture": self._handle_architecture,
            "get_features": self._handle_features,
            "get_risk_score": self._handle_risk_score,
            "get_bias_info": self._handle_bias_info,
            "get_drift_info": self._handle_drift_info,
            "get_explainability_info": self._handle_explainability_info,
            "get_recommendations": self._handle_recommendations,
            "compare_datasets": self._handle_dataset_comparison,
            "get_trends": self._handle_trends,
            "get_compliance": self._handle_compliance,
            "get_education": self._handle_education,
            "generate_report": self._handle_generate_report,
            "general_info": self._handle_general_info
        }
        
        handler = handlers.get(intent, self._handle_general_info)
        return handler(message)
    
    def _get_latest_audit(self) -> Optional[AuditResult]:
        """Get most recent audit result"""
        return self.db.query(AuditResult).order_by(desc(AuditResult.timestamp)).first()
    
    def _handle_overview(self, message: str) -> Dict[str, Any]:
        """Handle website overview queries"""
        return {
            "message": """🛡️ **SentinelAI - Making Deployed AI Accountable**

**What is SentinelAI?**
SentinelAI is an enterprise-grade AI governance platform that continuously monitors deployed machine learning models for bias, drift, and compliance issues. Think of it as a "security guard" for your AI systems.

**Core Purpose:**
We help organizations ensure their AI systems remain fair, accurate, and compliant with regulations after deployment. Many companies deploy AI models and then forget about them - we prevent that.

**Who is it for?**
• 🏢 Companies using AI in high-stakes decisions (hiring, lending, healthcare)
• ⚖️ Organizations needing regulatory compliance (EU AI Act, NYC Law 144)
• 👥 Teams responsible for AI governance and ethics
• 🔧 ML Engineers monitoring model performance

**Key Value:**
We convert complex AI monitoring metrics into a single **AI Risk Score (0-100)** that executives can understand, while providing detailed technical analysis for engineers.

**Quick Stats:**
• 🎯 Monitors 3 critical dimensions: Bias, Drift, Explainability
• 📊 Real-time risk assessment dashboard
• 📄 Audit-ready compliance reports
• 💡 Prioritized recommendations for fixing issues

Want to know more? Ask about our workflow, features, or problem statement!""",
            "type": "info",
            "quick_actions": ["View Workflow", "See Features", "Learn About Problem"]
        }
    
    def _handle_workflow(self, message: str) -> Dict[str, Any]:
        """Handle workflow queries"""
        return {
            "message": """🔄 **SentinelAI Complete Workflow**

**Step 1: Data Upload** 📤
• Upload your model's prediction data (CSV format)
• Or use our demo datasets (Clean, Biased, Drifted)
• System accepts features + predictions + protected attributes

**Step 2: Audit Execution** 🔍
• Click "Run Audit" to start analysis
• Three parallel detection engines activate:
  
  **a) Bias Detection Engine**
  • Calculates Disparate Impact ratios
  • Tests against 80% rule (EEOC guidelines)
  • Checks gender, age, and other protected attributes
  • Identifies discrimination patterns
  
  **b) Drift Detection Engine**
  • Compares current vs. baseline distributions
  • Runs Kolmogorov-Smirnov statistical tests
  • Detects feature-level distribution shifts
  • Measures prediction accuracy degradation
  
  **c) Explainability Engine**
  • Analyzes feature importance
  • Measures decision transparency
  • Checks audit trail coverage
  • Scores interpretability

**Step 3: Risk Score Calculation** 📊
• Combines results: 40% Bias + 35% Drift + 25% Explainability
• Generates single AI Risk Score (0-100)
• Assigns status: Safe (0-30), Warning (31-60), Critical (61-100)

**Step 4: Recommendations Generation** 💡
• AI analyzes all detected issues
• Ranks problems by severity (Critical → High → Medium → Low)
• Generates specific remediation actions
• Estimates impact of each fix

**Step 5: Compliance Check** ✅
• Tests against EU AI Act requirements
• Checks NYC Local Law 144 compliance
• Validates NIST AI RMF alignment
• Verifies IEEE 7000 standards

**Step 6: Report Generation** 📄
• Auto-generates executive summary
• Creates detailed technical analysis
• Produces audit-ready PDF report
• Includes all metrics, charts, and recommendations

**Step 7: Continuous Monitoring** 📈
• System stores audit history
• Tracks trends over time
• Alerts on deteriorating metrics
• Enables proactive governance

**Interactive Features:**
• 🤖 AI Chatbot for instant answers
• 📊 Real-time monitoring dashboard
• 📉 Historical trend charts
• 🔄 Dataset comparison tools

**Complete cycle takes < 30 seconds!**""",
            "type": "info",
            "quick_actions": ["Run Audit Now", "See Features", "View Architecture"]
        }
    
    def _handle_problem_statement(self, message: str) -> Dict[str, Any]:
        """Handle problem statement queries"""
        return {
            "message": """⚠️ **The AI Governance Crisis**

**The Critical Problem:**
As AI systems are increasingly deployed in high-stakes domains (hiring, lending, healthcare, criminal justice), organizations face a perfect storm of risks that existing tools don't adequately address.

**Four Major Challenges:**

**1. Regulatory Pressure** ⚖️
• **EU AI Act (2024)**: Strict requirements for high-risk AI systems
• **NYC Local Law 144 (2023)**: Mandatory bias audits for hiring AI
• **EEOC Guidelines**: Disparate impact violations can cost millions
• **Problem**: Companies lack tools to prove compliance

**2. Reputational Risk** 📰
• **Amazon (2018)**: Hiring AI showed gender bias - shut down
• **Apple Card (2019)**: Accused of gender discrimination in credit limits
• **Healthcare AI**: Racial bias in patient care algorithms
• **Problem**: One biased decision can destroy brand trust

**3. Technical Debt** 🔧
• **Model Drift**: Accuracy degrades over time (87% → 68%)
• **Silent Failures**: Models break slowly without alerts
• **No Monitoring**: Most teams deploy and forget
• **Problem**: Performance decay goes undetected for months

**4. Audit Challenges** 📋
• **No Standards**: Every company invents their own approach
• **Manual Process**: Audits take weeks with spreadsheets
• **Non-Technical Execs**: Can't understand ML metrics
• **Problem**: Can't prove due diligence to regulators

**Real-World Impact:**

💰 **Financial Risk**
• EEOC fines: $500K - $10M per violation
• Class action lawsuits: $100M+
• Lost contracts due to compliance failures

👥 **Human Cost**
• Qualified candidates wrongly rejected
• Loans denied due to biased algorithms
• Healthcare misdiagnosed by drifted models

📉 **Business Impact**
• Cannot deploy AI in regulated industries
• Competitive disadvantage vs. compliant companies
• Technical teams overwhelmed with manual audits

**The Gap:**
Existing tools either:
• Focus only on model training (not production monitoring)
• Provide raw metrics (no actionable insights)
• Require PhD-level expertise to interpret
• Don't generate compliance reports

**What's Missing:**
A unified platform that:
✅ Monitors production AI continuously
✅ Converts complex metrics to business KPIs
✅ Generates audit-ready reports automatically
✅ Provides actionable recommendations

This is why SentinelAI exists.""",
            "type": "info",
            "quick_actions": ["See Our Solution", "View Features", "Run Demo Audit"]
        }
    
    def _handle_solution(self, message: str) -> Dict[str, Any]:
        """Handle solution queries"""
        return {
            "message": """💡 **SentinelAI Solution Approach**

**Our Answer to AI Governance:**
A unified platform that makes AI accountability accessible to everyone - from executives to ML engineers.

**Core Solution Components:**

**1. Unified AI Risk Score** 🎯
• **Problem**: Too many metrics confuse decision-makers
• **Solution**: Single 0-100 score combining bias, drift, explainability
• **Impact**: Executives understand AI risk at a glance
• **Formula**: 40% Bias + 35% Drift + 25% (100-Explainability)

**2. Continuous Monitoring** 📊
• **Problem**: Most teams only audit once during training
• **Solution**: Real-time production monitoring dashboard
• **Impact**: Catch issues within days, not months
• **Features**: Live metrics, historical trends, automated alerts

**3. Automated Compliance** ✅
• **Problem**: Manual audits take weeks with spreadsheets
• **Solution**: One-click compliance reports in seconds
• **Impact**: Always audit-ready for regulators
• **Standards**: EU AI Act, NYC Law 144, NIST AI RMF, IEEE 7000

**4. Actionable Recommendations** 💡
• **Problem**: Metrics without guidance don't help
• **Solution**: Severity-ranked remediation playbook
• **Impact**: Engineers know exactly what to fix first
• **Intelligence**: AI-generated, context-aware actions

**5. Three Detection Engines** 🔍

**Bias Detection Engine:**
• Uses Disparate Impact analysis (EEOC 80% rule)
• Tests all protected attributes automatically
• Flags illegal discrimination patterns
• Provides detailed breakdowns by group

**Drift Detection Engine:**
• Kolmogorov-Smirnov statistical testing
• Feature-level distribution analysis
• Accuracy degradation tracking
• Automatic baseline comparison

**Explainability Engine:**
• Feature importance calculation
• Decision transparency scoring
• Audit trail completeness check
• Black box problem detection

**6. User Experience Design** 🎨
• **Problem**: Existing tools look like spreadsheets
• **Solution**: Premium dark UI with intuitive visualization
• **Impact**: Non-technical stakeholders can use it
• **Features**: Interactive charts, animated metrics, conversational AI

**7. AI Chatbot Assistant** 🤖
• **Problem**: Users need training to understand metrics
• **Solution**: Conversational AI explains everything
• **Impact**: Self-service support, faster insights
• **Capabilities**: Answers questions, explains concepts, guides actions

**Technical Implementation:**

**Backend:**
• FastAPI for high-performance REST APIs
• SQLAlchemy for audit history persistence
• NumPy/Pandas for statistical calculations
• ReportLab for PDF generation

**Frontend:**
• React + TypeScript for type-safe development
• Tailwind CSS for premium UI
• Framer Motion for smooth animations
• Recharts for data visualization

**Unique Advantages:**

✅ **Real Statistics** - Not fake demos, actual bias/drift algorithms
✅ **Production-Ready** - SQLite persistence, proper error handling
✅ **Enterprise UI** - Dark luxury theme, professional polish
✅ **Complete Solution** - End-to-end workflow from upload to report
✅ **Educational** - Chatbot teaches AI governance concepts

**Deployment Options:**
• 🌐 Cloud deployment (Vercel + Render)
• 💻 On-premise installation
• 🐳 Docker containerization
• 🔐 Enterprise SSO integration (future)

**Success Metrics:**
• ⚡ Audit time: 30 seconds (vs. weeks manually)
• 📊 Single risk score (vs. 50+ raw metrics)
• 📄 Instant reports (vs. days of documentation)
• 🎯 Zero ML expertise required for executives

**The Result:**
Organizations can now deploy AI confidently, knowing they have:
• Continuous monitoring for emerging issues
• Regulatory compliance documentation ready
• Clear guidance on fixing problems
• Executive visibility into AI risk

This is AI governance made simple.""",
            "type": "info",
            "quick_actions": ["See Workflow", "View Architecture", "Try Demo"]
        }
    
    def _handle_architecture(self, message: str) -> Dict[str, Any]:
        """Handle architecture queries"""
        return {
            "message": """🏗️ **SentinelAI Technical Architecture**

**System Overview:**
Three-tier architecture with frontend, backend, and data layers.

**Frontend Layer** 🎨
**Technology:** React 18 + TypeScript + Vite
• **Landing Page**: Hero section, features, call-to-action
• **Dashboard**: Main monitoring interface with live metrics
• **Components**:
  - RiskGauge: Animated 0-100 risk score meter
  - MetricCard: Individual metric displays
  - CompliancePanel: Regulatory status grid
  - RealTimeMonitor: Live metrics simulation
  - ModelHealth: Visual health status
  - ChatBot: Conversational AI interface
  - RecommendationsPanel: Prioritized action list

**Styling:**
• Tailwind CSS for utility-first styling
• Framer Motion for smooth animations
• Custom dark luxury theme (Navy + Gold)
• Fully responsive design

**Backend Layer** ⚙️
**Technology:** Python 3.11 + FastAPI
• **main.py**: Application entry point, CORS configuration
• **API Routes** (`/api/v1/`):
  - POST `/audit/start` - Initiate new audit
  - GET `/audit/result/{id}` - Retrieve audit by ID
  - GET `/audit/history` - Get audit history
  - POST `/audit/report/{id}` - Generate PDF report
  - POST `/chat` - Chatbot conversation

**Core Engines:**
1. **bias_detection.py**
   • Disparate Impact calculation
   • Protected attribute analysis
   • EEOC 80% rule compliance checking
   
2. **drift_detection.py**
   • Kolmogorov-Smirnov statistical testing
   • Feature distribution comparison
   • Accuracy degradation tracking
   
3. **explainability.py**
   • Feature importance scoring
   • Transparency metrics
   • Audit trail analysis

4. **audit_engine.py**
   • Orchestrates all detection engines
   • Calculates composite AI Risk Score
   • Coordinates audit workflow

**Supporting Services:**
• **recommendations.py**: Generates remediation actions
• **report_generator.py**: PDF report creation
• **chatbot.py**: Conversational AI with intent detection
• **dataset_generator.py**: Creates demo datasets
• **config.py**: System configuration constants

**Data Layer** 💾
**Technology:** SQLAlchemy + SQLite

**Database Schema:**
```
AuditResult {
  id: UUID (primary key)
  timestamp: DateTime
  dataset_mode: String (clean/biased/drifted)
  ai_risk_score: Float (0-100)
  bias_risk_score: Float
  drift_risk_score: Float
  explainability_score: Float
  bias_details: JSON
  drift_details: JSON
  explainability_details: JSON
  recommendations: JSON[]
  compliance_status: JSON
  executive_summary: Text
}
```

**File System:**
• `/data/` - Demo CSV datasets
• `/reports/` - Generated PDF reports
• `audit.db` - SQLite database

**Data Flow:**

1. **Upload Phase:**
   User → Frontend → POST /audit/start → Backend

2. **Processing Phase:**
   Backend loads dataset → Runs 3 engines in parallel → Calculates scores

3. **Storage Phase:**
   Results serialized to JSON → Saved to SQLite → Returns audit ID

4. **Visualization Phase:**
   Frontend polls /audit/result/{id} → Renders dashboard → Real-time updates

5. **Report Phase:**
   User requests report → Backend generates PDF → Returns downloadable file

**Security & Reliability:**
• ✅ Input validation with Pydantic schemas
• ✅ Error handling with try-except blocks
• ✅ CORS configuration for secure API access
• ✅ Type safety with TypeScript + Python type hints
• ✅ Audit trail persistence for reproducibility

**Performance Optimizations:**
• Parallel execution of detection engines
• Efficient pandas operations for data processing
• Lazy loading of large datasets
• Response caching for frequently accessed audits

**Deployment Architecture:**

**Development:**
```
Frontend: Vite dev server (Port 3000)
Backend: Uvicorn ASGI server (Port 8000)
Database: Local SQLite file
```

**Production:**
```
Frontend: Vercel (CDN-distributed)
Backend: Render.com (Auto-scaling)
Database: PostgreSQL (future migration)
```

**API Communication:**
• REST architecture with JSON payloads
• HTTP status codes for error handling
• Structured response format:
  ```json
  {
    "status": "success",
    "data": {...},
    "message": "..."
  }
  ```

**Extensibility:**
• Modular engine design for adding new detection types
• Plugin architecture for custom compliance frameworks
• API versioning for backwards compatibility
• Configuration-driven behavior

Want technical details on a specific component? Just ask!""",
            "type": "info",
            "quick_actions": ["View Workflow", "See Tech Stack", "Run Audit"]
        }
    
    def _handle_features(self, message: str) -> Dict[str, Any]:
        """Handle features queries"""
        return {
            "message": """✨ **SentinelAI Complete Features**

**Core Capabilities:**

**1. AI Risk Score (0-100)** 🎯
• Single composite metric for executive dashboards
• Combines bias, drift, and explainability
• Color-coded: Green (0-30), Yellow (31-60), Red (61-100)
• Real-time calculation and updates
• Historical tracking and trending

**2. Bias Detection** ⚖️
• **Disparate Impact Analysis**: EEOC 80% rule compliance
• **Protected Attributes**: Gender, age, race testing
• **Statistical Rigor**: Chi-square tests, acceptance rates
• **Visual Breakdown**: Group-by-group comparison
• **Legal Compliance**: Automatic flagging of violations
• **Detailed Reports**: Male vs. female rates, impact ratios

**3. Drift Detection** 📉
• **Statistical Testing**: Kolmogorov-Smirnov distribution tests
• **Feature-Level Analysis**: Individual feature drift tracking
• **Baseline Comparison**: Training vs. production data
• **P-value Thresholds**: Configurable significance levels
• **Accuracy Tracking**: Performance degradation alerts
• **Visual Distribution**: Histogram overlays

**4. Explainability Analysis** 🔍
• **Feature Importance**: Which variables drive decisions
• **Transparency Scoring**: Black box problem detection
• **Documentation Coverage**: Audit trail completeness
• **Decision Clarity**: How understandable are predictions
• **Regulatory Compliance**: EU AI Act transparency requirements

**5. Recommendations Engine** 💡
• **Severity Ranking**: Critical → High → Medium → Low
• **Actionable Steps**: Specific remediation guidance
• **Impact Estimation**: Expected improvement from each action
• **Prioritization**: Fix most critical issues first
• **Technical Details**: Code-level suggestions
• **Timeline Guidance**: Estimated effort per fix

**6. Compliance Tracking** ✅
• **EU AI Act**: Transparency and risk classification
• **NYC Local Law 144**: Automated employment decision audits
• **NIST AI RMF**: Risk management framework alignment
• **IEEE 7000**: Ethical AI standards
• **Auto-Reporting**: Compliance status per framework
• **Gap Analysis**: What's missing for full compliance

**7. PDF Report Generation** 📄
• **Executive Summary**: 1-page risk overview
• **Detailed Analysis**: Full technical breakdown
• **Visual Charts**: Graphs and metrics visualization
• **Recommendations**: Prioritized action plan
• **Audit Trail**: Timestamp, dataset, methodology
• **Regulator-Ready**: Professional formatting

**8. Interactive Dashboard** 📊
• **Risk Gauge**: Animated 0-100 meter with needle
• **Metric Cards**: Bias, drift, explainability tiles
• **Compliance Grid**: 4-framework status matrix
• **Real-Time Monitor**: Live simulated metrics
• **Model Health**: Visual system status
• **Trend Charts**: Historical performance graphs

**9. AI Chatbot Assistant** 🤖
• **Natural Language**: Ask questions conversationally
• **Context-Aware**: Understands your audit data
• **Educational**: Explains AI governance concepts
• **Guidance**: "What should I do next?"
• **Quick Actions**: One-click shortcuts
• **Multi-Turn**: Remembers conversation context

**10. Dataset Management** 📁
• **Three Demo Modes**: Clean, Biased, Drifted
• **CSV Upload**: Custom dataset support
• **Data Validation**: Automatic format checking
• **Feature Detection**: Auto-identifies protected attributes
• **Comparison Tools**: Side-by-side dataset analysis
• **Historical Storage**: All audits saved for later

**11. Real-Time Monitoring** ⚡
• **Live Metrics**: Simulated production monitoring
• **Auto-Refresh**: Dashboard updates every 5 seconds
• **Anomaly Detection**: Alerts on sudden changes
• **Threshold Warnings**: Configurable risk levels
• **Email Alerts**: Future feature for critical events

**12. Audit History** 📚
• **Full Timeline**: All past audits with timestamps
• **Trend Analysis**: Risk score over time
• **Dataset Comparison**: Clean vs. biased vs. drifted
• **Reproducibility**: Re-run any historical audit
• **Export Options**: CSV, JSON, PDF downloads

**UI/UX Features:**

🎨 **Premium Design**
• Dark luxury theme (Navy + Gold)
• Smooth animations with Framer Motion
• Responsive layout (desktop + tablet)
• Accessibility considerations

⚡ **Performance**
• < 30 second audit execution
• Instant dashboard loading
• Optimized API calls
• Caching for repeated queries

🔒 **Security** (Future Enhancements)
• Role-based access control
• API authentication
• Encrypted sensitive data
• Audit log for compliance

**What Makes Us Different:**

✅ **Real Algorithms** - Not fake demos
✅ **Complete Workflow** - Upload → Audit → Report
✅ **Business + Technical** - Serves both audiences
✅ **Educational** - Learn while you audit
✅ **Production-Ready** - Built for real deployment

**Try It Now:**
• Select a dataset (Clean, Biased, or Drifted)
• Click "Run Audit"
• Explore the results in < 30 seconds!

Need details on any specific feature? Just ask!""",
            "type": "info",
            "quick_actions": ["Run Audit", "View Workflow", "See Architecture"]
        }
    
    def _handle_risk_score(self, message: str) -> Dict[str, Any]:
        """Handle risk score queries"""
        audit = self._get_latest_audit()
        
        if not audit:
            return {
                "message": "No audit data available yet. Run an audit first to see your AI Risk Score.",
                "type": "info",
                "quick_actions": ["Run Audit"]
            }
        
        risk_emoji = "🔴" if audit.ai_risk_score > 60 else "🟡" if audit.ai_risk_score > 30 else "✅"
        status = "Critical" if audit.ai_risk_score > 60 else "Warning" if audit.ai_risk_score > 30 else "Safe"
        
        message_text = f"""{risk_emoji} **Current AI Risk Score: {audit.ai_risk_score}/100** ({status})

**Breakdown:**
• Bias Risk: {audit.bias_risk_score}/100 {"🔴" if audit.bias_risk_score > 60 else "🟡" if audit.bias_risk_score > 30 else "✅"}
• Drift Risk: {audit.drift_risk_score}/100 {"🔴" if audit.drift_risk_score > 60 else "🟡" if audit.drift_risk_score > 30 else "✅"}
• Explainability: {audit.explainability_score}/100 {"🔴" if audit.explainability_score < 40 else "🟡" if audit.explainability_score < 70 else "✅"}

**Dataset:** {audit.dataset_mode}
**Last Audit:** {audit.timestamp.strftime('%Y-%m-%d %H:%M')}

{self._get_risk_interpretation(audit.ai_risk_score)}"""
        
        return {
            "message": message_text,
            "type": "success",
            "data": {
                "risk_score": audit.ai_risk_score,
                "bias_score": audit.bias_risk_score,
                "drift_score": audit.drift_risk_score,
                "explainability_score": audit.explainability_score
            },
            "quick_actions": ["View Details", "Get Recommendations", "Run New Audit"]
        }
    
    def _handle_bias_info(self, message: str) -> Dict[str, Any]:
        """Handle bias-related queries"""
        audit = self._get_latest_audit()
        
        if not audit:
            return {
                "message": "No audit data available. Run an audit to check for bias.",
                "type": "info"
            }
        
        bias_details = audit.bias_details or {}
        
        # Gender bias
        gender_di = bias_details.get("gender_disparate_impact", 0)
        gender_status = "✅ Compliant" if gender_di >= 0.80 else "❌ Illegal Discrimination"
        
        # Age bias
        age_di = bias_details.get("age_disparate_impact", 0)
        age_status = "✅ Compliant" if age_di >= 0.80 else "❌ Illegal Discrimination"
        
        message_text = f"""**Bias Analysis Report**

**Overall Bias Risk:** {audit.bias_risk_score}/100 {"🔴" if audit.bias_risk_score > 60 else "🟡" if audit.bias_risk_score > 30 else "✅"}

**Gender Bias:**
• Disparate Impact: {gender_di:.2f} (Threshold: 0.80)
• Status: {gender_status}
• Male Acceptance: {bias_details.get('male_acceptance_rate', 0):.1f}%
• Female Acceptance: {bias_details.get('female_acceptance_rate', 0):.1f}%

**Age Bias:**
• Disparate Impact: {age_di:.2f} (Threshold: 0.80)
• Status: {age_status}

{self._get_bias_explanation(gender_di, age_di)}"""
        
        return {
            "message": message_text,
            "type": "warning" if audit.bias_risk_score > 60 else "success",
            "data": bias_details,
            "quick_actions": ["Get Fix Recommendations", "View Full Report"]
        }
    
    def _handle_drift_info(self, message: str) -> Dict[str, Any]:
        """Handle drift-related queries"""
        audit = self._get_latest_audit()
        
        if not audit:
            return {
                "message": "No audit data available. Run an audit to check for drift.",
                "type": "info"
            }
        
        drift_details = audit.drift_details or {}
        
        message_text = f"""**Drift Analysis Report**

**Overall Drift Risk:** {audit.drift_risk_score}/100 {"🔴" if audit.drift_risk_score > 60 else "🟡" if audit.drift_risk_score > 30 else "✅"}

**Distribution Shift Detection:**
• KS Statistic: {drift_details.get('ks_statistic', 0):.3f} (Threshold: 0.15)
• P-value: {drift_details.get('p_value', 0):.4f}
• Status: {"⚠️ Significant Drift" if drift_details.get('ks_statistic', 0) > 0.15 else "✅ Stable Distribution"}

**Feature Drift:**"""
        
        feature_drifts = drift_details.get('feature_drifts', {})
        for feature, ks_val in list(feature_drifts.items())[:3]:
            status = "🔴" if ks_val > 0.15 else "✅"
            message_text += f"\n• {feature}: {ks_val:.3f} {status}"
        
        message_text += f"\n\n{self._get_drift_explanation(drift_details.get('ks_statistic', 0))}"
        
        return {
            "message": message_text,
            "type": "warning" if audit.drift_risk_score > 60 else "success",
            "data": drift_details,
            "quick_actions": ["Get Retrain Recommendations", "View Trends"]
        }
    
    def _handle_explainability_info(self, message: str) -> Dict[str, Any]:
        """Handle explainability queries"""
        audit = self._get_latest_audit()
        
        if not audit:
            return {
                "message": "No audit data available. Run an audit to check explainability.",
                "type": "info"
            }
        
        exp_details = audit.explainability_details or {}
        
        message_text = f"""**Explainability Analysis**

**Score:** {audit.explainability_score}/100 {"✅" if audit.explainability_score > 70 else "🟡" if audit.explainability_score > 40 else "🔴"}

**Key Metrics:**
• Feature Documentation: {exp_details.get('documentation_coverage', 0):.1f}%
• Decision Clarity: {exp_details.get('clarity_score', 0):.1f}%
• Audit Trail: {exp_details.get('audit_trail_coverage', 0):.1f}%

**Interpretation:**
{exp_details.get('explanation', 'Model transparency metrics calculated.')}

**Why Explainability Matters:**
• ⚖️ Legal requirement (EU AI Act, NYC Law 144)
• 👥 Customer trust and satisfaction
• 🏛️ Regulatory compliance
• 🔧 Easier debugging and improvement"""
        
        return {
            "message": message_text,
            "type": "success" if audit.explainability_score > 60 else "warning",
            "data": exp_details,
            "quick_actions": ["Improve Transparency", "View Documentation"]
        }
    
    def _handle_recommendations(self, message: str) -> Dict[str, Any]:
        """Handle recommendation requests"""
        audit = self._get_latest_audit()
        
        if not audit:
            return {
                "message": "No audit data available. Run an audit to get recommendations.",
                "type": "info"
            }
        
        recommendations = audit.recommendations or []
        
        if not recommendations:
            return {
                "message": "✅ Great! No recommendations at this time. Your model is performing well.",
                "type": "success"
            }
        
        message_text = f"**Recommendations ({len(recommendations)} actions)**\n\n"
        
        for i, rec in enumerate(recommendations[:5], 1):
            severity = rec.get('severity', 'MEDIUM')
            emoji = "🔴" if severity == "CRITICAL" else "🟡" if severity == "HIGH" else "🟢"
            message_text += f"{emoji} **{severity}** - {rec.get('action', '')}\n"
            message_text += f"   Impact: {rec.get('impact', '')}\n\n"
        
        if len(recommendations) > 5:
            message_text += f"...and {len(recommendations) - 5} more recommendations."
        
        return {
            "message": message_text,
            "type": "info",
            "data": recommendations,
            "quick_actions": ["View All", "Generate Action Plan"]
        }
    
    def _handle_dataset_comparison(self, message: str) -> Dict[str, Any]:
        """Handle dataset comparison requests"""
        
        # Get recent audits for different datasets
        audits = self.db.query(AuditResult).order_by(desc(AuditResult.timestamp)).limit(10).all()
        
        if len(audits) < 2:
            return {
                "message": "Not enough data to compare. Run audits on different datasets (clean, biased, drifted) to see comparisons.",
                "type": "info"
            }
        
        # Group by dataset type
        by_dataset = {}
        for audit in audits:
            if audit.dataset_type not in by_dataset:
                by_dataset[audit.dataset_type] = audit
        
        message_text = "**Dataset Comparison**\n\n"
        
        for dataset_type, audit in by_dataset.items():
            status_emoji = "🔴" if audit.ai_risk_score > 60 else "🟡" if audit.ai_risk_score > 30 else "✅"
            message_text += f"**{dataset_type.upper()}** {status_emoji}\n"
            message_text += f"• Risk Score: {audit.ai_risk_score}/100\n"
            message_text += f"• Bias: {audit.bias_risk_score}/100\n"
            message_text += f"• Drift: {audit.drift_risk_score}/100\n\n"
        
        return {
            "message": message_text,
            "type": "info",
            "quick_actions": ["Run New Comparison", "Export Details"]
        }
    
    def _handle_trends(self, message: str) -> Dict[str, Any]:
        """Handle historical trend requests"""
        
        # Get audits from last 30 days
        thirty_days_ago = datetime.now() - timedelta(days=30)
        audits = self.db.query(AuditResult).filter(
            AuditResult.timestamp >= thirty_days_ago
        ).order_by(AuditResult.timestamp).all()
        
        if len(audits) < 2:
            return {
                "message": "Not enough historical data yet. Run more audits over time to see trends.",
                "type": "info"
            }
        
        # Calculate trend
        first_risk = audits[0].ai_risk_score
        last_risk = audits[-1].ai_risk_score
        change = last_risk - first_risk
        change_pct = (change / first_risk * 100) if first_risk > 0 else 0
        
        trend_emoji = "📈" if change > 0 else "📉" if change < 0 else "→"
        trend_status = "increasing" if change > 0 else "decreasing" if change < 0 else "stable"
        
        message_text = f"""**30-Day Trend Analysis**

{trend_emoji} Risk score is **{trend_status}** ({change:+.1f} points, {change_pct:+.1f}%)

**Timeline:**
• {audits[0].timestamp.strftime('%b %d')}: Risk = {audits[0].ai_risk_score}
• {audits[-1].timestamp.strftime('%b %d')}: Risk = {audits[-1].ai_risk_score}

**Total Audits:** {len(audits)} in last 30 days

{self._get_trend_interpretation(change)}"""
        
        return {
            "message": message_text,
            "type": "warning" if change > 5 else "success",
            "quick_actions": ["View Chart", "Export History"]
        }
    
    def _handle_compliance(self, message: str) -> Dict[str, Any]:
        """Handle compliance-related queries"""
        audit = self._get_latest_audit()
        
        if not audit:
            return {
                "message": "Run an audit to check compliance status.",
                "type": "info"
            }
        
        compliance_status = audit.compliance_status or {}
        
        message_text = """**Compliance Status**

"""
        
        frameworks = {
            "eu_ai_act": "🇪🇺 EU AI Act",
            "nist_ai_rmf": "🏛️ NIST AI RMF",
            "nyc_law_144": "🗽 NYC Local Law 144",
            "ieee_7000": "⚙️ IEEE 7000"
        }
        
        for key, name in frameworks.items():
            status = compliance_status.get(key, False)
            emoji = "✅" if status else "❌"
            message_text += f"{emoji} **{name}**: {'Compliant' if status else 'Non-Compliant'}\n"
        
        compliant_count = sum(1 for v in compliance_status.values() if v)
        total_count = len(compliance_status)
        
        message_text += f"\n**Overall: {compliant_count}/{total_count} standards met**"
        
        if compliant_count < total_count:
            message_text += "\n\n⚠️ Action required to achieve full compliance. View recommendations for next steps."
        
        return {
            "message": message_text,
            "type": "success" if compliant_count == total_count else "warning",
            "quick_actions": ["View Requirements", "Get Remediation Plan"]
        }
    
    def _handle_education(self, message: str) -> Dict[str, Any]:
        """Handle educational/help queries"""
        
        # Detect specific topic
        if "disparate impact" in message:
            return self._explain_disparate_impact()
        elif "drift" in message and ("what is" in message or "define" in message):
            return self._explain_drift()
        elif "explainability" in message or "black box" in message:
            return self._explain_explainability()
        elif "risk score" in message:
            return self._explain_risk_score()
        else:
            return self._general_help()
    
    def _handle_generate_report(self, message: str) -> Dict[str, Any]:
        """Handle report generation requests"""
        return {
            "message": "📄 To generate a PDF report, use the 'Download Report' button on the dashboard. The report includes:\n\n• Executive Summary\n• Detailed Bias Analysis\n• Drift Detection Results\n• Explainability Metrics\n• Prioritized Recommendations\n• Compliance Status\n\nReports are audit-ready and suitable for regulatory submission.",
            "type": "info",
            "quick_actions": ["Go to Dashboard"]
        }
    
    def _handle_general_info(self, message: str) -> Dict[str, Any]:
        """Handle general queries"""
        return {
            "message": """👋 **Welcome to SentinelAI Assistant!**

I'm your AI governance expert. I can help you understand everything about SentinelAI and your model's health.

**🎯 About SentinelAI:**
• "Tell me about SentinelAI" - Complete overview
• "How does the workflow work?" - Step-by-step process
• "What problem does it solve?" - Problem statement
• "What's the solution approach?" - Our methodology
• "Show me the architecture" - Technical details
• "What are all the features?" - Complete capability list

**📊 Your Model Analysis:**
• "What's my current risk score?" - Overall AI risk
• "Show me bias metrics" - Fairness analysis
• "Is my model drifting?" - Distribution shifts
• "How explainable is my model?" - Transparency check
• "What should I fix?" - Prioritized recommendations

**📈 Monitoring & History:**
• "Show historical trends" - Risk over time
• "Compare datasets" - Clean vs. biased vs. drifted
• "Am I compliant?" - Regulatory status
• "Generate a report" - PDF documentation

**📚 Learn AI Governance:**
• "What is disparate impact?" - Bias explained
• "Explain model drift" - Distribution shifts
• "What is the black box problem?" - Explainability
• "How is risk score calculated?" - Methodology

**💡 Quick Actions:**
• Run an audit to see your model's health
• Chat with me to understand results
• Download compliance reports for regulators

What would you like to explore first?""",
            "type": "info",
            "quick_actions": ["About SentinelAI", "View Workflow", "Check Risk Score", "Run Audit"]
        }
    
    # Helper methods for interpretations and explanations
    
    def _get_risk_interpretation(self, score: float) -> str:
        """Get risk score interpretation"""
        if score > 60:
            return "⚠️ **High Risk** - Immediate action required. Critical governance issues detected."
        elif score > 30:
            return "🟡 **Medium Risk** - Action recommended. Monitor closely and address issues."
        else:
            return "✅ **Low Risk** - Model is performing well. Continue regular monitoring."
    
    def _get_bias_explanation(self, gender_di: float, age_di: float) -> str:
        """Get bias explanation"""
        if gender_di < 0.80 or age_di < 0.80:
            return "⚠️ **Legal Violation**: Disparate impact below 0.80 threshold violates EEOC guidelines and NYC Local Law 144. Immediate remediation required to avoid legal liability."
        else:
            return "✅ **Compliant**: Your model meets the 80% rule for fairness. Continue monitoring to maintain compliance."
    
    def _get_drift_explanation(self, ks_stat: float) -> str:
        """Get drift explanation"""
        if ks_stat > 0.15:
            return "⚠️ **Significant Drift**: Input data distribution has shifted significantly from training data. Model accuracy may be compromised. Consider retraining."
        else:
            return "✅ **Stable**: No significant distribution drift detected. Model is still aligned with current data patterns."
    
    def _get_trend_interpretation(self, change: float) -> str:
        """Get trend interpretation"""
        if change > 10:
            return "🚨 **Alert**: Risk increasing rapidly. Investigate root causes immediately."
        elif change > 5:
            return "⚠️ **Warning**: Upward risk trend detected. Monitor closely."
        elif change < -5:
            return "✅ **Improving**: Risk decreasing. Recent changes are working well."
        else:
            return "→ **Stable**: Risk levels relatively stable over time."
    
    def _explain_disparate_impact(self) -> Dict[str, Any]:
        """Explain disparate impact"""
        return {
            "message": """**Disparate Impact Explained**

Disparate Impact measures whether an AI system discriminates against protected groups.

**Formula:**
```
DI = (Protected Group Rate) / (Majority Group Rate)
```

**Example:**
• Female acceptance: 60%
• Male acceptance: 80%
• DI = 60 ÷ 80 = 0.75

**Legal Threshold: 0.80** (The "80% Rule")
• DI ≥ 0.80 = ✅ Compliant
• DI < 0.80 = ❌ Illegal discrimination

**Origin:** 
• Griggs v. Duke Power (1971)
• EEOC Uniform Guidelines (1978)
• NYC Local Law 144 (2023)

This is the gold standard for detecting AI bias in hiring, lending, and other high-stakes decisions.""",
            "type": "info"
        }
    
    def _explain_drift(self) -> Dict[str, Any]:
        """Explain drift"""
        return {
            "message": """**Model Drift Explained**

Model drift occurs when the statistical properties of your input data change over time, making your model less accurate.

**Types of Drift:**
• **Data Drift**: Input distribution changes
• **Concept Drift**: Relationship between inputs and outputs changes

**Example:**
Your loan model was trained in 2023:
• Average income: $50K
• Credit scores: 650-750

In 2026, economy changed:
• Average income: $65K (inflation)
• Credit scores: 700-800 (different lending standards)

**Detection:** We use Kolmogorov-Smirnov test
• KS statistic > 0.15 = Significant drift
• Requires model retraining

**Impact:** Accuracy can drop from 87% to 68% if drift goes undetected!""",
            "type": "info"
        }
    
    def _explain_explainability(self) -> Dict[str, Any]:
        """Explain explainability"""
        return {
            "message": """**Black Box Problem & Explainability**

Many AI models make decisions that humans can't understand or explain. This is the "black box problem."

**Why It Matters:**
• ⚖️ **Legal**: EU AI Act & NYC Law 144 require explainable decisions
• 👥 **Trust**: Customers want to know why they were rejected
• 🔧 **Debugging**: Can't fix what you don't understand

**What We Measure:**
1. **Feature Importance**: Which factors drive decisions?
2. **Decision Clarity**: Are boundaries clear or fuzzy?
3. **Audit Trail**: Can you reproduce and justify decisions?

**Example:**
❌ Bad: "AI rejected your loan" (no explanation)
✅ Good: "Rejected due to: debt ratio (45%) above threshold (40%), insufficient income relative to requested amount"

**Score > 70 = Explainable and audit-ready**""",
            "type": "info"
        }
    
    def _explain_risk_score(self) -> Dict[str, Any]:
        """Explain risk score"""
        return {
            "message": """**AI Risk Score Explained**

A single metric (0-100) that combines three critical governance dimensions:

**Formula:**
```
Risk = 40% × Bias + 35% × Drift + 25% × (100 - Explainability)
```

**Why These Weights?**
• **40% Bias**: Discrimination is the #1 legal risk
• **35% Drift**: Accuracy matters for business outcomes
• **25% Explainability**: Required for regulatory compliance

**Interpretation:**
• 0-30: ✅ Safe - Good governance
• 31-60: 🟡 Warning - Action needed
• 61-100: 🔴 Critical - Immediate intervention

**Example:**
• Bias: 85 (bad)
• Drift: 20 (good)
• Explainability: 68 (okay)

Risk = 0.4×85 + 0.35×20 + 0.25×(100-68) = **49** 🟡

This gives executives a simple dashboard while maintaining statistical rigor underneath.""",
            "type": "info"
        }
    
    def _general_help(self) -> Dict[str, Any]:
        """General help message"""
        return {
            "message": """**SentinelAI Complete Help Guide**

**🎯 Understanding SentinelAI:**
• "What is SentinelAI?" / "About" - Platform overview
• "How does it work?" / "Workflow" - Step-by-step process
• "What problem does it solve?" - Problem statement
• "What's the solution?" - Our approach
• "Show architecture" - Technical stack
• "List all features" - Complete capabilities

**📊 Analyzing Your Model:**
• "What's my risk score?" - Overall AI risk assessment
• "Show bias analysis" - Fairness metrics and disparate impact
• "Check for drift" - Distribution shift detection
• "Explainability score" - Transparency metrics
• "What are my issues?" - Problems detected

**💡 Taking Action:**
• "What should I fix?" - Prioritized recommendations
• "How do I improve?" - Remediation guidance
• "Generate report" - Create PDF documentation
• "Run audit" - Start new analysis

**📈 Monitoring & Trends:**
• "Show trends" / "History" - Risk over time
• "Compare datasets" - Clean vs. biased vs. drifted
• "How has my model changed?" - Performance evolution

**🏛️ Compliance & Regulations:**
• "Am I compliant?" - Regulatory status
• "EU AI Act" - European compliance
• "NYC Law 144" - New York hiring AI law
• "NIST AI RMF" - Risk management framework

**📚 Educational Resources:**
• "What is disparate impact?" - Bias detection explained
• "Explain drift" - Model degradation concepts
• "What is the black box problem?" - Explainability
• "How is risk calculated?" - Scoring methodology
• "Define [any AI term]" - Concept explanations

**🤖 Chatbot Tips:**
• Ask questions naturally - I understand context
• Be specific if you want detailed information
• Use quick action buttons for common tasks
• I remember our conversation history

**Example Questions:**
• "Tell me everything about how SentinelAI works from start to finish"
• "My risk score is 75, what's causing it?"
• "Explain our complete workflow in detail"
• "What's the problem statement and solution?"
• "Compare my biased dataset to the clean one"

Need help with something specific? Just ask!""",
            "type": "info",
            "quick_actions": ["About Platform", "View Features", "Check Risk Score"]
        }


def create_chat_response(message: str, db: Session) -> Dict[str, Any]:
    """Create chatbot response (main entry point)"""
    chatbot = SentinelChatbot(db)
    return chatbot.process_query(message)
