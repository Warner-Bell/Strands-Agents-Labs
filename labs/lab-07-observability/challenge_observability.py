#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 7 CHALLENGE: Implement Agent Observability                    ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  OBJECTIVE: Add logging, metrics, and tracing to your agents                 ║
║                                                                              ║
║  SKILLS TESTED:                                                              ║
║  - Implementing custom callback handlers for logging                         ║
║  - Tracking agent metrics (tokens, latency, tool usage)                      ║
║  - Creating structured logs for debugging                                    ║
║  - Building observability dashboards                                         ║
║                                                                              ║
║  INSTRUCTIONS:                                                               ║
║  1. Replace all _____ blanks with the correct code                           ║
║  2. Follow the hints provided in comments                                    ║
║  3. Run the file to test your solution                                       ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from strands import Agent
from dotenv import load_dotenv
import time
import json
from datetime import datetime

class Colors:
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    DIM = '\033[2m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

# ============================================================================
# CHALLENGE PART A: Create a Metrics Tracker
# ============================================================================
# TODO: Implement a class to track agent metrics

class AgentMetrics:
    """Tracks metrics for agent interactions."""
    
    def __init__(self):
        # TODO: Initialize metric counters
        self.total_requests = _____
        self.total_tokens = _____
        self.total_latency = _____
        self.tool_calls = {}  # Track tool usage counts
        self.errors = _____
        self.start_time = None
    
    def start_request(self):
        """Mark the start of a request for latency tracking."""
        # TODO: Record the start time
        self._____ = time.time()
    
    def end_request(self, tokens_used: int = 0):
        """Mark the end of a request and update metrics."""
        if self.start_time:
            # TODO: Calculate latency and update totals
            latency = time.time() - self._____
            self.total_latency += _____
            self.total_tokens += _____
            self.total_requests += _____
            self.start_time = None
            return latency
        return 0
    
    def record_tool_call(self, tool_name: str):
        """Record a tool being called."""
        # TODO: Increment the count for this tool
        if tool_name not in self.tool_calls:
            self.tool_calls[tool_name] = _____
        self.tool_calls[tool_name] += _____
    
    def record_error(self):
        """Record an error occurrence."""
        self.errors += _____
    
    def get_summary(self) -> dict:
        """Get a summary of all metrics."""
        avg_latency = self.total_latency / self.total_requests if self.total_requests > 0 else 0
        
        return {
            "total_requests": self._____,
            "total_tokens": self._____,
            "total_errors": self._____,
            "average_latency_seconds": round(_____, 3),
            "tool_usage": self._____
        }
    
    def print_summary(self):
        """Print a formatted metrics summary."""
        summary = self.get_summary()
        print(f"\n{Colors.BLUE}{'='*50}{Colors.RESET}")
        print(f"{Colors.BLUE}{Colors.BOLD}  AGENT METRICS SUMMARY{Colors.RESET}")
        print(f"{Colors.BLUE}{'='*50}{Colors.RESET}")
        print(f"  Total Requests:    {summary['total_requests']}")
        print(f"  Total Tokens:      {summary['total_tokens']}")
        print(f"  Total Errors:      {summary['total_errors']}")
        print(f"  Avg Latency:       {summary['average_latency_seconds']}s")
        print(f"  Tool Usage:")
        for tool, count in summary['tool_usage'].items():
            print(f"    - {tool}: {count} calls")
        print(f"{Colors.BLUE}{'='*50}{Colors.RESET}\n")

# ============================================================================
# CHALLENGE PART B: Create a Logging Callback Handler
# ============================================================================
# TODO: Implement a callback handler that logs agent activity

class ObservabilityCallback:
    """Callback handler with logging and metrics tracking."""
    
    def __init__(self, metrics: AgentMetrics, verbose: bool = True):
        self.metrics = _____
        self.verbose = _____
        self.current_response = ""
    
    def __call__(self, **kwargs):
        """Handle callback events from the agent."""
        # TODO: Extract event data
        data = kwargs.get("_____", "")
        event_type = kwargs.get("event_type", "unknown")
        
        # Log the event if verbose
        if self.verbose and data:
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            # TODO: Print the data with timestamp (dim color for logs)
            print(f"{Colors._____}{data}{Colors.RESET}", end="", flush=True)
        
        # Track response content
        if data:
            self.current_response += _____
        
        # TODO: Check for tool calls in the event
        tool_name = kwargs.get("tool_name")
        if tool_name:
            self.metrics._____(tool_name)
            if self.verbose:
                print(f"\n{Colors.YELLOW}🔧 Tool called: {tool_name}{Colors.RESET}")
    
    def reset_response(self):
        """Reset the current response buffer."""
        self.current_response = ""

# ============================================================================
# CHALLENGE PART C: Create a Structured Logger
# ============================================================================
# TODO: Implement structured logging for agent events

class StructuredLogger:
    """Creates structured log entries for agent events."""
    
    def __init__(self, log_file: str = None):
        self.log_file = log_file
        self.logs = []
    
    def log(self, event_type: str, data: dict):
        """Create a structured log entry."""
        # TODO: Create a log entry with timestamp and event data
        entry = {
            "timestamp": datetime.now()._____(),  # ISO format
            "event_type": _____,
            "data": _____
        }
        
        self.logs.append(entry)
        
        # Optionally write to file
        if self.log_file:
            with open(self.log_file, "a") as f:
                f.write(json.dumps(entry) + "\n")
        
        return entry
    
    def log_request(self, query: str):
        """Log an incoming request."""
        return self.log("request", {"query": _____})
    
    def log_response(self, response: str, latency: float):
        """Log a response with metrics."""
        return self.log("response", {
            "response_length": len(_____),
            "latency_seconds": _____
        })
    
    def log_error(self, error: str):
        """Log an error."""
        return self.log("error", {"message": _____})
    
    def get_logs(self) -> list:
        """Get all log entries."""
        return self._____

def main():
    load_dotenv()
    
    print("=== Lab 7 Challenge: Agent Observability ===\n")
    
    # ========================================================================
    # CHALLENGE PART D: Set Up Observability Components
    # ========================================================================
    # TODO: Initialize the metrics tracker and logger
    
    metrics = _____()
    logger = _____()
    
    # TODO: Create the callback handler with metrics
    callback = _____(metrics=_____, verbose=True)
    
    # Create the agent with observability
    system_prompt = """
    You are a helpful assistant. Answer questions concisely.
    When asked about calculations, show your work.
    """
    
    agent = Agent(
        system_prompt=system_prompt,
        callback_handler=_____
    )
    
    print("✅ Observable agent ready!\n")
    
    # ========================================================================
    # CHALLENGE PART E: Test with Observability
    # ========================================================================
    test_queries = [
        "What is 25 * 4?",
        "Explain photosynthesis in one sentence.",
        "What are three benefits of exercise?",
    ]
    
    print("=== Running Observable Tests ===\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 50)
        
        # TODO: Log the request
        logger._____(query)
        
        # TODO: Start metrics tracking
        metrics._____()
        
        # Reset callback response buffer
        callback._____()
        
        try:
            print(f"{Colors.GREEN}", end="")
            agent(query)
            print(f"{Colors.RESET}")
            
            # TODO: End metrics tracking (estimate tokens from response length)
            estimated_tokens = len(callback.current_response) // 4
            latency = metrics._____(tokens_used=_____)
            
            # TODO: Log the response
            logger._____(callback.current_response, latency)
            
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}")
            # TODO: Record the error in metrics and logger
            metrics._____()
            logger._____(str(e))
    
    # ========================================================================
    # CHALLENGE PART F: Display Results
    # ========================================================================
    # TODO: Print the metrics summary
    metrics._____()
    
    # Display structured logs
    print(f"{Colors.MAGENTA}{'='*50}{Colors.RESET}")
    print(f"{Colors.MAGENTA}{Colors.BOLD}  STRUCTURED LOGS{Colors.RESET}")
    print(f"{Colors.MAGENTA}{'='*50}{Colors.RESET}")
    
    for log_entry in logger.get_logs():
        print(f"{Colors.DIM}{json.dumps(log_entry, indent=2)}{Colors.RESET}")
    
    # ========================================================================
    # REFLECTION QUESTIONS
    # ========================================================================
    """
    Q1: What metrics are most important for monitoring agent performance?
    A1: _____
    
    Q2: How would you set up alerts based on these metrics?
    A2: _____
    
    Q3: What additional information would you want to log in production?
    A3: _____
    
    Q4: How would you integrate this with a monitoring service like CloudWatch?
    A4: _____
    """

if __name__ == "__main__":
    main()
