#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 6 CHALLENGE: Build a Multi-Agent System                       ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Create a team of specialized agents that work together           ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Creating multiple specialized agents                                      ║
║  - Designing agent communication patterns                                    ║
║  - Orchestrating agent collaboration                                         ║
║  - Combining agent outputs for comprehensive results                         ║
║                                                                              ║
║  SCENARIO:                                                                   ║
║  Build a "Content Creation Team" with:                                       ║
║  - Research Agent: Gathers information on topics                             ║
║  - Writer Agent: Creates content based on research                           ║
║  - Editor Agent: Reviews and improves the content                            ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
║                                                                              ║
║  NOTE: This challenge intentionally builds the hand-rolled version of the   ║
║  pipeline (manually calling each agent and passing strings between them)    ║
║  so you understand what's happening under the hood. Once you've completed  ║
║  it, compare against `multi_agent_team.py` in this lab, which solves the    ║
║  same problem with the SDK's native `strands.multiagent.GraphBuilder` -     ║
║  the recommended approach for real projects.                                ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent
from dotenv import load_dotenv

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def main():
    load_dotenv()
    
    print("=== Lab 6 Challenge: Content Creation Team ===\n")
    
    # ========================================================================
    # CHALLENGE PART A: Create the Research Agent
    # ========================================================================
    # TODO: Design a system prompt for a research specialist
    # The research agent should:
    # - Gather key facts and information
    # - Identify main points and themes
    # - Provide structured research summaries
    
    research_prompt = """
    You are a research specialist.
    
    ROLE:
    - Gather and organize information on any topic
    - Identify _____ key points
    - Provide _____ and _____
    
    OUTPUT FORMAT:
    - Start with a brief topic overview
    - List 3-5 key facts or points
    - Note any important considerations
    - Keep research concise but comprehensive
    """
    
    # TODO: Create the research agent
    # HINT: Use a simple callback that prints in BLUE
    def research_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors._____}{data}{Colors.RESET}", end="", flush=True)
    
    research_agent = Agent(
        system_prompt=_____,
        callback_handler=_____
    )
    
    # ========================================================================
    # CHALLENGE PART B: Create the Writer Agent
    # ========================================================================
    # TODO: Design a system prompt for a content writer
    # The writer agent should:
    # - Take research and create engaging content
    # - Write in a clear, accessible style
    # - Structure content logically
    
    writer_prompt = """
    You are a professional content writer.
    
    ROLE:
    - Transform research into engaging content
    - Write in a _____ and _____ style
    - Structure content with clear _____
    
    OUTPUT FORMAT:
    - Compelling introduction
    - Well-organized body paragraphs
    - Strong conclusion
    - Keep content focused and readable
    """
    
    def writer_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
    
    writer_agent = _____(
        system_prompt=_____,
        callback_handler=_____
    )
    
    # ========================================================================
    # CHALLENGE PART C: Create the Editor Agent
    # ========================================================================
    # TODO: Design a system prompt for an editor
    # The editor agent should:
    # - Review content for clarity and flow
    # - Suggest improvements
    # - Check for consistency and accuracy
    
    editor_prompt = """
    You are a professional editor.
    
    ROLE:
    - Review content for _____ and _____
    - Suggest specific _____
    - Ensure _____ and accuracy
    
    OUTPUT FORMAT:
    - Overall assessment (1-2 sentences)
    - List of specific improvements made
    - Final polished version of the content
    """
    
    def editor_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.MAGENTA}{data}{Colors.RESET}", end="", flush=True)
    
    editor_agent = _____(
        system_prompt=_____,
        callback_handler=_____
    )
    
    print("✅ Content Creation Team assembled!\n")
    print("Team members:")
    print(f"  {Colors.BLUE}📚 Research Agent{Colors.RESET}")
    print(f"  {Colors.GREEN}✍️  Writer Agent{Colors.RESET}")
    print(f"  {Colors.MAGENTA}📝 Editor Agent{Colors.RESET}\n")
    
    # ========================================================================
    # CHALLENGE PART D: Orchestrate the Team
    # ========================================================================
    # TODO: Create a workflow that passes information between agents
    
    def create_content(topic: str) -> None:
        """
        Orchestrate the content creation team to produce polished content.
        
        Workflow:
        1. Research Agent gathers information
        2. Writer Agent creates content from research
        3. Editor Agent polishes the final piece
        """
        print(f"{Colors.CYAN}Topic: {topic}{Colors.RESET}\n")
        print("=" * 70)
        
        # Step 1: Research
        print(f"\n{Colors.BLUE}{Colors.BOLD}📚 STEP 1: RESEARCH{Colors.RESET}")
        print("-" * 40)
        
        # TODO: Call the research agent with a research prompt
        # HINT: Ask it to research the given topic
        research_query = f"Research the following topic and provide key facts: {_____}"
        
        print(f"{Colors.BLUE}", end="")
        # TODO: Call the research agent and capture the result
        research_result = _____(_____)
        print(f"{Colors.RESET}\n")
        
        # Step 2: Writing
        print(f"\n{Colors.GREEN}{Colors.BOLD}✍️  STEP 2: WRITING{Colors.RESET}")
        print("-" * 40)
        
        # TODO: Pass the research to the writer agent
        # HINT: Include the research result in the prompt
        writer_query = f"""
        Based on this research, write a short article:
        
        Research: {_____}
        
        Create engaging content about: {topic}
        """
        
        print(f"{Colors.GREEN}", end="")
        # TODO: Call the writer agent
        writer_result = _____(_____)
        print(f"{Colors.RESET}\n")
        
        # Step 3: Editing
        print(f"\n{Colors.MAGENTA}{Colors.BOLD}📝 STEP 3: EDITING{Colors.RESET}")
        print("-" * 40)
        
        # TODO: Pass the written content to the editor
        editor_query = f"""
        Review and improve this content:
        
        {_____}
        
        Provide the polished final version.
        """
        
        print(f"{Colors.MAGENTA}", end="")
        # TODO: Call the editor agent
        _____(_____)
        print(f"{Colors.RESET}\n")
        
        print("=" * 70)
        print(f"{Colors.YELLOW}✅ Content creation complete!{Colors.RESET}\n")
    
    # ========================================================================
    # CHALLENGE PART E: Test the Team
    # ========================================================================
    # TODO: Choose a topic for the team to work on
    test_topic = "_____"
    
    print("=== Running Content Creation Workflow ===\n")
    create_content(test_topic)
    
    # ========================================================================
    # BONUS: Interactive Mode
    # ========================================================================
    print("\n=== Interactive Mode ===")
    print("Enter a topic for the team to create content about (type 'quit' to exit):\n")
    
    try:
        while True:
            topic = input(f"{Colors.CYAN}{Colors.BOLD}Topic: {Colors.RESET}").strip()
            if topic.lower() in ['quit', 'exit']:
                break
            if topic:
                create_content(topic)
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye!{Colors.RESET}")
    
    # ========================================================================
    # REFLECTION QUESTIONS
    # ========================================================================
    """
    Q1: How did each agent's specialization affect the final output?
    A1: _____
    
    Q2: What challenges did you face in passing information between agents?
    A2: _____
    
    Q3: How would you improve the workflow for better results?
    A3: _____
    
    Q4: What other multi-agent scenarios could benefit from this pattern?
    A4: _____
    """

if __name__ == "__main__":
    main()
