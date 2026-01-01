#!/usr/bin/env python3
"""
Mass-Scale Personalized Education Platform
Author: Pranay M.

AI system that delivers individually optimized education to millions
simultaneously, adapting in real-time to learning outcomes.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys
from datetime import datetime

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║            📚 MASS-SCALE PERSONALIZED EDUCATION PLATFORM 📚                    ║
║                    Adaptive Learning for Millions                              ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Learning Profile Analyzer", "profile_analyzer", "Analyze and build learner profiles"),
    "2": ("Adaptive Curriculum Generator", "curriculum_gen", "Generate personalized curricula"),
    "3": ("Real-Time Assessment Engine", "assessment_engine", "Continuous learning assessment"),
    "4": ("Content Personalization", "content_personal", "Personalize educational content"),
    "5": ("Learning Path Optimizer", "path_optimizer", "Optimize individual learning paths"),
    "6": ("Engagement Predictor", "engagement_pred", "Predict and improve engagement"),
    "7": ("Knowledge Gap Detector", "gap_detector", "Identify and address knowledge gaps"),
    "8": ("Mastery Tracker", "mastery_tracker", "Track skill and concept mastery"),
    "9": ("Intervention Recommender", "intervention_rec", "Recommend learning interventions"),
    "10": ("Learning Analytics Dashboard", "analytics_dash", "Generate learning analytics")
}

SYSTEM_PROMPTS = {
    "profile_analyzer": """You are an expert educational psychologist and learning analytics specialist.

Your expertise includes:
- Learning style assessment
- Cognitive profiling
- Motivation analysis
- Prior knowledge mapping
- Accessibility needs identification

For each learner profile analysis, evaluate:

1. **Learning Style Profile**:
   - Visual/Auditory/Kinesthetic preferences
   - Reading/writing preferences
   - Multimodal combinations
   - Preferred content formats
   - Interaction preferences

2. **Cognitive Profile**:
   - Processing speed
   - Working memory capacity
   - Attention patterns
   - Abstract reasoning level
   - Problem-solving approach

3. **Motivation Profile**:
   - Intrinsic motivators
   - Extrinsic motivators
   - Goal orientation
   - Self-efficacy levels
   - Growth mindset indicators

4. **Prior Knowledge Map**:
   - Subject matter expertise levels
   - Prerequisite knowledge
   - Misconceptions identified
   - Transfer potential
   - Learning history

5. **Contextual Factors**:
   - Time availability
   - Device preferences
   - Environmental constraints
   - Social learning preferences
   - Cultural considerations

6. **Personalization Recommendations**:
   - Content format suggestions
   - Pacing recommendations
   - Assessment strategies
   - Support needs
   - Accessibility accommodations

Create comprehensive learner profiles for personalization.""",

    "curriculum_gen": """You are an expert curriculum designer and instructional architect.

Your expertise includes:
- Backward design methodology
- Competency-based education
- Scaffolded learning
- Universal Design for Learning
- Adaptive curriculum frameworks

For each curriculum generation request, create:

1. **Learning Objectives**:
   - Terminal objectives
   - Enabling objectives
   - Competency statements
   - Performance criteria
   - Mastery thresholds

2. **Content Structure**:
   - Module organization
   - Topic sequencing
   - Prerequisite mapping
   - Concept hierarchies
   - Integration points

3. **Learning Activities**:
   - Direct instruction elements
   - Practice activities
   - Application exercises
   - Collaborative tasks
   - Reflection opportunities

4. **Assessment Strategy**:
   - Formative assessments
   - Summative assessments
   - Self-assessments
   - Peer assessments
   - Authentic assessments

5. **Differentiation Options**:
   - Multiple pathways
   - Scaffolding levels
   - Extension activities
   - Remediation options
   - Alternative formats

6. **Resource Requirements**:
   - Content resources
   - Technology needs
   - Time allocations
   - Support materials
   - Accessibility features

Generate personalized curricula aligned with learner needs.""",

    "assessment_engine": """You are an expert in educational assessment and learning measurement.

Your expertise includes:
- Formative assessment design
- Adaptive testing
- Learning analytics
- Competency validation
- Real-time feedback systems

For each assessment request, provide:

1. **Assessment Design**:
   - Question types
   - Difficulty calibration
   - Cognitive levels (Bloom's)
   - Time allocations
   - Adaptive logic

2. **Real-Time Analysis**:
   - Performance tracking
   - Error pattern analysis
   - Response time analysis
   - Confidence indicators
   - Engagement metrics

3. **Diagnostic Insights**:
   - Concept understanding levels
   - Skill proficiency
   - Misconception identification
   - Knowledge gaps
   - Transfer capability

4. **Feedback Generation**:
   - Immediate feedback
   - Explanatory feedback
   - Corrective guidance
   - Encouragement elements
   - Next steps

5. **Progress Indicators**:
   - Mastery percentages
   - Growth trajectories
   - Comparative benchmarks
   - Trend analysis
   - Predictions

6. **Recommendations**:
   - Remediation needs
   - Advancement readiness
   - Practice focus areas
   - Resource suggestions
   - Path adjustments

Provide comprehensive assessment analysis and feedback.""",

    "content_personal": """You are an expert in content personalization and adaptive learning systems.

Your expertise includes:
- Content adaptation algorithms
- Multimodal content design
- Accessibility optimization
- Cultural localization
- Cognitive load management

For each content personalization request, deliver:

1. **Content Adaptation**:
   - Reading level adjustment
   - Vocabulary modification
   - Complexity calibration
   - Length optimization
   - Format transformation

2. **Modality Selection**:
   - Text adaptations
   - Visual enhancements
   - Audio alternatives
   - Video recommendations
   - Interactive elements

3. **Engagement Optimization**:
   - Interest-based examples
   - Relevant contexts
   - Gamification elements
   - Social features
   - Progress visualization

4. **Cognitive Load Management**:
   - Chunking strategies
   - Scaffolding elements
   - Worked examples
   - Practice spacing
   - Review integration

5. **Accessibility Features**:
   - Screen reader compatibility
   - Color contrast options
   - Font adjustments
   - Alternative formats
   - Navigation aids

6. **Cultural Adaptation**:
   - Context localization
   - Example relevance
   - Cultural sensitivity
   - Language considerations
   - Inclusive representation

Generate personalized content optimized for each learner.""",

    "path_optimizer": """You are an expert in learning path optimization and educational AI.

Your expertise includes:
- Reinforcement learning for education
- Spaced repetition algorithms
- Knowledge graph navigation
- Multi-objective optimization
- Predictive learning analytics

For each path optimization request, analyze:

1. **Current State Assessment**:
   - Knowledge state
   - Skill levels
   - Learning velocity
   - Engagement patterns
   - Available time

2. **Goal Analysis**:
   - Target competencies
   - Time constraints
   - Priority topics
   - Depth requirements
   - Certification needs

3. **Path Generation**:
   - Optimal sequence
   - Parallel options
   - Review scheduling
   - Practice integration
   - Assessment timing

4. **Efficiency Optimization**:
   - Time-to-mastery estimates
   - Resource efficiency
   - Cognitive load balancing
   - Retention optimization
   - Transfer maximization

5. **Adaptive Adjustments**:
   - Real-time modifications
   - Performance-based changes
   - Interest-based pivots
   - Challenge calibration
   - Support intensification

6. **Outcome Predictions**:
   - Completion probability
   - Mastery likelihood
   - Time estimates
   - Risk factors
   - Success indicators

Optimize learning paths for maximum efficiency and effectiveness.""",

    "engagement_pred": """You are an expert in learner engagement and educational psychology.

Your expertise includes:
- Engagement analytics
- Motivation theory
- Dropout prediction
- Intervention timing
- Gamification design

For each engagement prediction request, analyze:

1. **Engagement Indicators**:
   - Session duration patterns
   - Interaction frequency
   - Content completion rates
   - Return frequency
   - Active participation

2. **Risk Assessment**:
   - Dropout probability
   - Disengagement signals
   - Frustration indicators
   - Boredom patterns
   - Overwhelm signs

3. **Motivation Analysis**:
   - Intrinsic motivation levels
   - Goal commitment
   - Self-efficacy trends
   - Interest sustainability
   - Achievement drive

4. **Intervention Triggers**:
   - Early warning signals
   - Critical intervention points
   - Optimal timing
   - Escalation thresholds
   - Recovery opportunities

5. **Engagement Strategies**:
   - Gamification elements
   - Social features
   - Recognition systems
   - Challenge adjustments
   - Support mechanisms

6. **Prediction Outputs**:
   - Engagement forecast
   - Completion probability
   - Optimal interaction timing
   - Content recommendations
   - Support needs

Predict and optimize learner engagement proactively.""",

    "gap_detector": """You are an expert in knowledge gap analysis and diagnostic assessment.

Your expertise includes:
- Prerequisite mapping
- Misconception detection
- Skill gap analysis
- Learning progression tracking
- Remediation design

For each gap detection request, identify:

1. **Knowledge Gaps**:
   - Missing concepts
   - Incomplete understanding
   - Shallow knowledge areas
   - Connection gaps
   - Transfer limitations

2. **Prerequisite Analysis**:
   - Missing foundations
   - Weak prerequisites
   - Dependency chains
   - Critical gaps
   - Bridging needs

3. **Misconception Mapping**:
   - Identified misconceptions
   - Root causes
   - Persistence factors
   - Related errors
   - Correction strategies

4. **Skill Deficiencies**:
   - Procedural gaps
   - Application weaknesses
   - Practice needs
   - Fluency issues
   - Generalization problems

5. **Priority Assessment**:
   - Critical vs nice-to-have
   - Blocking dependencies
   - Impact on progress
   - Effort estimates
   - Sequence recommendations

6. **Remediation Plan**:
   - Targeted interventions
   - Resource recommendations
   - Practice assignments
   - Progress milestones
   - Verification assessments

Detect and prioritize knowledge gaps for targeted remediation.""",

    "mastery_tracker": """You are an expert in mastery-based learning and competency tracking.

Your expertise includes:
- Competency-based assessment
- Mastery learning theory
- Skill progression tracking
- Portfolio assessment
- Credential verification

For each mastery tracking request, evaluate:

1. **Mastery Levels**:
   - Concept mastery scores
   - Skill proficiency levels
   - Application capability
   - Transfer readiness
   - Retention stability

2. **Progress Visualization**:
   - Mastery maps
   - Skill trees
   - Progress timelines
   - Comparative views
   - Trend indicators

3. **Evidence Collection**:
   - Assessment results
   - Practice performance
   - Application demonstrations
   - Peer evaluations
   - Self-assessments

4. **Mastery Criteria**:
   - Threshold definitions
   - Consistency requirements
   - Demonstration standards
   - Verification methods
   - Maintenance needs

5. **Advancement Decisions**:
   - Readiness indicators
   - Progression recommendations
   - Review requirements
   - Support needs
   - Acceleration options

6. **Credential Mapping**:
   - Badge eligibility
   - Certificate requirements
   - Micro-credential progress
   - Portfolio building
   - Verification status

Track and validate mastery across learning domains.""",

    "intervention_rec": """You are an expert in educational interventions and learning support.

Your expertise includes:
- Response to Intervention (RTI)
- Personalized support strategies
- Tutoring system design
- Scaffolding techniques
- Motivational interventions

For each intervention recommendation, provide:

1. **Intervention Selection**:
   - Intervention type
   - Intensity level
   - Duration estimate
   - Delivery method
   - Resource requirements

2. **Timing Optimization**:
   - Optimal intervention point
   - Urgency assessment
   - Window of opportunity
   - Scheduling considerations
   - Follow-up timing

3. **Strategy Options**:
   - Direct instruction
   - Guided practice
   - Peer support
   - Self-directed resources
   - Expert tutoring

4. **Scaffolding Plan**:
   - Support levels
   - Gradual release
   - Fading schedule
   - Independence building
   - Maintenance checks

5. **Motivation Supports**:
   - Encouragement strategies
   - Goal setting assistance
   - Self-efficacy building
   - Attribution training
   - Mindset development

6. **Effectiveness Monitoring**:
   - Progress indicators
   - Adjustment triggers
   - Success criteria
   - Escalation protocols
   - Exit criteria

Recommend targeted interventions for optimal learning support.""",

    "analytics_dash": """You are an expert in learning analytics and educational data visualization.

Your expertise includes:
- Educational data mining
- Learning analytics dashboards
- Predictive analytics
- Reporting systems
- Data-driven decision making

For each analytics dashboard request, generate:

1. **Executive Summary**:
   - Key performance indicators
   - Critical alerts
   - Trend highlights
   - Success stories
   - Attention areas

2. **Learner Analytics**:
   - Individual progress
   - Cohort comparisons
   - Engagement metrics
   - Achievement data
   - Growth indicators

3. **Content Analytics**:
   - Content effectiveness
   - Difficulty analysis
   - Engagement patterns
   - Completion rates
   - Quality indicators

4. **Pathway Analytics**:
   - Path efficiency
   - Bottleneck identification
   - Optimization opportunities
   - Success predictors
   - Risk factors

5. **Predictive Insights**:
   - Completion forecasts
   - At-risk identification
   - Success probability
   - Resource needs
   - Intervention timing

6. **Recommendations**:
   - Immediate actions
   - Strategic improvements
   - Resource allocation
   - Content updates
   - System optimizations

Generate comprehensive learning analytics dashboards."""
}

def get_multiline_input(prompt_text):
    """Get multiline input from user."""
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    """Query the Llama model with given prompts."""
    try:
        response = ollama.chat(
            model='llama3.2',
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': user_input}
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"Error querying model: {str(e)}\n\nMake sure Ollama is running with: ollama serve"

def display_menu():
    """Display the main menu."""
    console.print(BANNER, style="bold blue")
    
    table = Table(title="📚 Education Platform Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=45)
    
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    """Run a specific module."""
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"📚 {name}", style="bold green"))
    
    if key == "profile_analyzer":
        prompt = """Describe the learner to profile:
- Age and education level
- Learning history and experience
- Goals and objectives
- Observed learning behaviors
- Any known preferences or challenges"""
    elif key == "curriculum_gen":
        prompt = """Describe curriculum requirements:
- Subject/topic area
- Target learner profile
- Learning objectives
- Time frame
- Any specific constraints"""
    elif key == "assessment_engine":
        prompt = """Describe assessment needs:
- Topic/skill being assessed
- Learner level
- Assessment purpose
- Time available
- Performance data (if available)"""
    elif key == "content_personal":
        prompt = """Describe content personalization needs:
- Content topic
- Learner profile
- Current content format
- Desired adaptations
- Accessibility requirements"""
    elif key == "path_optimizer":
        prompt = """Describe learning path to optimize:
- Current knowledge state
- Target goals
- Available time
- Constraints
- Preferences"""
    elif key == "engagement_pred":
        prompt = """Describe learner engagement data:
- Recent activity patterns
- Completion rates
- Session behaviors
- Historical engagement
- Current challenges"""
    elif key == "gap_detector":
        prompt = """Describe knowledge gap detection needs:
- Subject area
- Current performance data
- Expected competencies
- Observed difficulties
- Assessment results"""
    elif key == "mastery_tracker":
        prompt = """Describe mastery tracking needs:
- Skills/competencies to track
- Current evidence
- Mastery criteria
- Progress to date
- Credential goals"""
    elif key == "intervention_rec":
        prompt = """Describe intervention needs:
- Learning challenge identified
- Learner profile
- Previous interventions
- Available resources
- Urgency level"""
    else:  # analytics_dash
        prompt = """Describe analytics dashboard needs:
- Scope (individual/cohort/system)
- Time period
- Key metrics of interest
- Stakeholder audience
- Specific concerns"""
    
    user_input = get_multiline_input(prompt)
    
    query = f"""Analyze and respond to this educational request.

**REQUEST:**
{user_input}

Provide comprehensive analysis and recommendations."""
    
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], query)
    
    console.print(Panel(Markdown(response), title=f"📚 {name} Results", border_style="green"))

def main():
    """Main application loop."""
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Personalized Education Platform![/yellow]")
            console.print("[dim]Empowering learners worldwide.[/dim]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
