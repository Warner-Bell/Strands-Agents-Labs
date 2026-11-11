#!/usr/bin/env python3
# Shebang above - allows direct execution on Unix systems
"""
Lab 7: Observable Agent with Metrics and Logging            # Module docstring - describes file purpose
Demonstrates implementing observability for agent monitoring.
"""

from strands import Agent                                   # Import Agent class - core Strands framework component
from dotenv import load_dotenv                              # Import load_dotenv - loads .env file variables
import time                                                 # Import time - for latency tracking
import json                                                 # Import json - for structured logging
from datetime import datetime                               # Import datetime - for timestamps
from typing import Dict, List, Any                          # Import typing - for type hints

# ANSI color codes for terminal output
class Colors:
    CYAN = '\033[96m'       # User query color
    GREEN = '\033[92m'      # Agent response color
    YELLOW = '\033[93m'     # Warning/info color
    RED = '\033[91m'        # Error color
    BLUE = '\033[94m'       # Metrics color
    MAGENTA = '\033[95m'    # Log color
    DIM = '\033[2m'         # Dim text
    BOLD = '\033[1m'        # Bold text
    RESET = '\033[0m'       # Reset to default


class AgentMetrics:
    """Tracks metrics for agent interactions."""
    
    def __init__(self):
        self.total_requests = 0
        self.total_tokens_estimate = 0
        self.total_latency = 0.0
        self.tool_calls: Dict[str, int] = {}
        self.errors = 0
        self._start_time = None
        self._current_response = ""
    
    def start_request(self):
        """Mark the start of a request."""
        self._start_time = time.time()
        self._current_response = ""
    
    def add_response_chunk(self, chunk: str):
        """Add a chunk to the current response."""
        self._current_response += chunk
    
    def end_request(self) -> float:
        """Mark the end of a request and return latency."""
        if self._start_time:
            latency = time.time() - self._start_time
            self.total_latency += latency
            self.total_requests += 1
            # Estimate tokens (rough: ~4 chars per token)
            self.total_tokens_estimate += len(self._current_response) // 4
            self._start_time = None
            return latency
        return 0.0
    
    def record_tool_call(self, tool_name: str):
        """Record a tool being called."""
        if tool_name not in self.tool_calls:
            self.tool_calls[tool_name] = 0
        self.tool_calls[tool_name] += 1
    
    def record_error(self):
        """Record an error."""
        self.errors += 1
    
    def get_summary(self) -> Dict[str, Any]:
        """Get metrics summary."""
        avg_latency = self.total_latency / self.total_requests if self.total_requests > 0 else 0
        return {
            "total_requests": self.total_requests,
            "total_tokens_estimate": self.total_tokens_estimate,
            "total_errors": self.errors,
            "average_latency_seconds": round(avg_latency, 3),
            "tool_usage": self.tool_calls
        }
    
    def print_summary(self):
        """Print formatted metrics summary."""
        summary = self.get_summary()
        print(f"\n{Colors.BLUE}{'='*50}{Colors.RESET}")
        print(f"{Colors.BLUE}{Colors.BOLD}  📊 AGENT METRICS SUMMARY{Colors.RESET}")
        print(f"{Colors.BLUE}{'='*50}{Colors.RESET}")
        print(f"  Total Requests:      {summary['total_requests']}")
        print(f"  Est. Tokens Used:    {summary['total_tokens_estimate']}")
        print(f"  Total Errors:        {summary['total_errors']}")
        print(f"  Avg Latency:         {summary['average_latency_seconds']}s")
        if summary['tool_usage']:
            print(f"  Tool Usage:")
            for tool, count in summary['tool_usage'].items():
                print(f"    - {tool}: {count} calls")
        print(f"{Colors.BLUE}{'='*50}{Colors.RESET}\n")


class StructuredLogger:
    """Creates structured log entries for agent events."""
    
    def __init__(self):
        self.logs: List[Dict[str, Any]] = []
    
    def log(self, event_type: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a structured log entry."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": event_type,
            "data": data
        }
        self.logs.append(entry)
        return entry
    
    def log_request(self, query: str) -> Dict[str, Any]:
        """Log an incoming request."""
        return self.log("request", {
            "query": query,
            "query_length": len(query)
        })
    
    def log_response(self, response_length: int, latency: float) -> Dict[str, Any]:
        """Log a response."""
        return self.log("response", {
            "response_length": response_length,
            "latency_seconds": round(latency, 3)
        })
    
    def log_error(self, error: str) -> Dict[str, Any]:
        """Log an error."""
        return self.log("error", {"message": error})
    
    def get_logs(self) -> List[Dict[str, Any]]:
        """Get all log entries."""
        return self.logs
    
    def print_logs(self, last_n: int = 10):
        """Print recent log entries."""
        print(f"\n{Colors.MAGENTA}{'='*50}{Colors.RESET}")
        print(f"{Colors.MAGENTA}{Colors.BOLD}  📋 STRUCTURED LOGS (last {last_n}){Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*50}{Colors.RESET}")
        
        recent_logs = self.logs[-last_n:] if len(self.logs) > last_n else self.logs
        for log_entry in recent_logs:
            print(f"{Colors.DIM}{json.dumps(log_entry, indent=2)}{Colors.RESET}")
        print(f"{Colors.MAGENTA}{'='*50}{Colors.RESET}\n")


class ObservableAgent:
    """Agent wrapper with built-in observability."""
    
    def __init__(self, system_prompt: str = None):
        self.metrics = AgentMetrics()
        self.logger = StructuredLogger()
        
        # Create callback that tracks metrics
        def observable_callback(**kwargs):
            data = kwargs.get("data", "")
            if data:
                self.metrics.add_response_chunk(data)
                print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
            
            # Check for tool calls
            tool_name = kwargs.get("tool_name")
            if tool_name:
                self.metrics.record_tool_call(tool_name)
                print(f"\n{Colors.YELLOW}🔧 Tool: {tool_name}{Colors.RESET}", end="")
        
        self.agent = Agent(
            system_prompt=system_prompt,
            callback_handler=observable_callback
        )
    
    def query(self, user_input: str) -> str:
        """Query the agent with full observability."""
        # Log request
        self.logger.log_request(user_input)
        
        # Start metrics
        self.metrics.start_request()
        
        try:
            # Call agent
            result = self.agent(user_input)
            
            # End metrics and log response
            latency = self.metrics.end_request()
            self.logger.log_response(
                len(self.metrics._current_response),
                latency
            )
            
            return result
            
        except Exception as e:
            self.metrics.record_error()
            self.logger.log_error(str(e))
            raise
    
    def print_metrics(self):
        """Print metrics summary."""
        self.metrics.print_summary()
    
    def print_logs(self, last_n: int = 10):
        """Print recent logs."""
        self.logger.print_logs(last_n)


def main():                                                 # Main function - entry point for script logic
    load_dotenv()                                           # Reads .env file and sets environment variables
    
    print("=== Lab 7: Observable Agent ===\n")
    
    # ========================================================================
    # STEP 1: Create Observable Agent
    # ========================================================================
    
    system_prompt = """
    You are a helpful assistant. Provide concise, accurate answers.
    When asked about calculations, show your work briefly.
    """
    
    print("Creating observable agent...")
    agent = ObservableAgent(system_prompt=system_prompt)
    print("✅ Observable agent ready!\n")
    
    # ========================================================================
    # STEP 2: Test Queries with Observability
    # ========================================================================
    
    test_queries = [
        "What is 25 * 4?",
        "Explain photosynthesis in one sentence.",
        "What are three benefits of exercise?",
        "Write a haiku about coding.",
    ]
    
    print("=== Running Observable Tests ===\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 50)
        
        try:
            print(f"{Colors.GREEN}", end="")
            agent.query(query)
            print(f"{Colors.RESET}\n")
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
    
    # ========================================================================
    # STEP 3: Display Observability Data
    # ========================================================================
    
    agent.print_metrics()
    agent.print_logs()
    
    # ========================================================================
    # STEP 4: Explain Observability Concepts
    # ========================================================================
    
    print("=== Observability Concepts ===")
    print("""
    📊 METRICS - Quantitative measurements
       - Request count, latency, token usage
       - Error rates, tool usage frequency
       - Used for: Dashboards, alerts, cost tracking
    
    📋 LOGGING - Structured event records
       - Timestamps, event types, data payloads
       - Request/response details, errors
       - Used for: Debugging, auditing, compliance
    
    🔍 TRACING - Request flow tracking
       - Follow a request through the system
       - See which tools were called and when
       - Used for: Performance analysis, debugging
    
    🎯 WHY OBSERVABILITY MATTERS:
       - Debug production issues quickly
       - Monitor costs and performance
       - Ensure quality and reliability
       - Meet compliance requirements
    """)
    
    # ========================================================================
    # STEP 5: Interactive Mode
    # ========================================================================
    
    print("\n=== Interactive Mode ===")
    print("Ask questions and see metrics tracked (type 'quit' to exit):")
    print("Commands: 'metrics' - show metrics, 'logs' - show logs\n")
    
    try:
        while True:
            user_input = input(f"{Colors.CYAN}{Colors.BOLD}You: {Colors.RESET}").strip()
            
            if user_input.lower() in ['quit', 'exit']:
                break
            elif user_input.lower() == 'metrics':
                agent.print_metrics()
                continue
            elif user_input.lower() == 'logs':
                agent.print_logs()
                continue
            
            if user_input:
                try:
                    print(f"\n{Colors.GREEN}", end="")
                    agent.query(user_input)
                    print(f"{Colors.RESET}\n")
                except Exception as e:
                    print(f"{Colors.RED}Error: {e}{Colors.RESET}\n")
                    
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}👋 Goodbye!{Colors.RESET}")
        agent.print_metrics()

if __name__ == "__main__":                                  # Guard clause - only runs when executed directly
    main()                                                  # Execute main function
