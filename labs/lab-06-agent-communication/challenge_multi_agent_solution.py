#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 6 CHALLENGE SOLUTION: Build a Multi-Agent System              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  This is the completed solution for reference.                               ║
║  Try to complete challenge_multi_agent.py on your own first!                 ║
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
    
    print("=== Lab 6 Challenge Solution: Content Creation Team ===\n")
    
    # Research Agent
    research_prompt = """
    You are a research specialist.
    
    ROLE:
    - Gather and organize information on any topic
    - Identify 3-5 key points
    - Provide facts and sources
    
    OUTPUT FORMAT:
    - Start with a brief topic overview
    - List 3-5 key facts or points
    - Note any important considerations
    - Keep research concise but comprehensive
    """
    
    def research_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.BLUE}{data}{Colors.RESET}", end="", flush=True)
    
    research_agent = Agent(
        system_prompt=research_prompt,
        callback_handler=research_callback
    )
    
    # Writer Agent
    writer_prompt = """
    You are a professional content writer.
    
    ROLE:
    - Transform research into engaging content
    - Write in a clear and accessible style
    - Structure content with clear sections
    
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
    
    writer_agent = Agent(
        system_prompt=writer_prompt,
        callback_handler=writer_callback
    )
    
    # Editor Agent
    editor_prompt = """
    You are a professional editor.
    
    ROLE:
    - Review content for clarity and flow
    - Suggest specific improvements
    - Ensure consistency and accuracy
    
    OUTPUT FORMAT:
    - Overall assessment (1-2 sentences)
    - List of specific improvements made
    - Final polished version of the content
    """
    
    def editor_callback(**kwargs):
        data = kwargs.get("data", "")
        if data:
            print(f"{Colors.MAGENTA}{data}{Colors.RESET}", end="", flush=True)
    
    editor_agent = Agent(
        system_prompt=editor_prompt,
        callback_handler=editor_callback
    )
    
    print("✅ Content Creation Team assembled!\n")
    print("Team members:")
    print(f"  {Colors.BLUE}📚 Research Agent{Colors.RESET}")
    print(f"  {Colors.GREEN}✍️  Writer Agent{Colors.RESET}")
    print(f"  {Colors.MAGENTA}📝 Editor Agent{Colors.RESET}\n")
    
    def create_content(topic: str) -> None:
        """Orchestrate the content creation team."""
        print(f"{Colors.CYAN}Topic: {topic}{Colors.RESET}\n")
        print("=" * 70)
        
        # Step 1: Research
        print(f"\n{Colors.BLUE}{Colors.BOLD}📚 STEP 1: RESEARCH{Colors.RESET}")
        print("-" * 40)
        
        research_query = f"Research the following topic and provide key facts: {topic}"
        
        print(f"{Colors.BLUE}", end="")
        research_result = research_agent(research_query)
        print(f"{Colors.RESET}\n")
        
        # Step 2: Writing
        print(f"\n{Colors.GREEN}{Colors.BOLD}✍️  STEP 2: WRITING{Colors.RESET}")
        print("-" * 40)
        
        writer_query = f"""
        Based on this research, write a short article:
        
        Research: {research_result}
        
        Create engaging content about: {topic}
        """
        
        print(f"{Colors.GREEN}", end="")
        writer_result = writer_agent(writer_query)
        print(f"{Colors.RESET}\n")
        
        # Step 3: Editing
        print(f"\n{Colors.MAGENTA}{Colors.BOLD}📝 STEP 3: EDITING{Colors.RESET}")
        print("-" * 40)
        
        editor_query = f"""
        Review and improve this content:
        
        {writer_result}
        
        Provide the polished final version.
        """
        
        print(f"{Colors.MAGENTA}", end="")
        editor_agent(editor_query)
        print(f"{Colors.RESET}\n")
        
        print("=" * 70)
        print(f"{Colors.YELLOW}✅ Content creation complete!{Colors.RESET}\n")
    
    # Test the team
    test_topic = "The benefits of cloud computing for small businesses"
    
    print("=== Running Content Creation Workflow ===\n")
    create_content(test_topic)
    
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


if __name__ == "__main__":
    main()
