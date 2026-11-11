#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║            LAB 7 CHALLENGE SOLUTION: Implement Agent Observability           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  This is the completed solution for reference.                               ║
║  Try to complete challenge_observability.py on your own first!               ║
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


class AgentMetrics:
    """Tracks metrics for agent interactions."""
    
    def __init__(self):
        self.total_requests = 0
        self.total_tokens = 0
        self.total_latency = 0.0
        self.tool_calls = {}
        self.errors = 0
        self.start_time = None
    
    def start_request(self):
        """Mark the start of a request for latency tracking."""
        self.start_time = time.time()
    
    def end_request(self, tokens_used: int = 0):
        """Mark the end of a request and update metrics."""
        if self.start_time:
            latency = time.time() - self.start_time
            self.total_latency += latency
            self.total_tokens += tokens_used
            self.total_requests += 1
            self.start_time = None
            return latency
        return 0
    
    def record_tool_call(self, tool_name: str):
        """Record a tool being called."""
        if tool_name not in self.tool_calls:
            self.tool_calls[tool_name] = 0
        self.tool_calls[tool_name] += 1
    
    def record_error(self):
        """Record an error occurrence."""
        self.errors += 1
    
    def get_summary(self) -> dict:
        """Get a summary of all metrics."""
        avg_latency = self.total_latency / self.total_requests if self.total_requests > 0 else 0
        
        return {
            "total_requests": self.total_requests,
            "total_tokens": self.total_tokens,
            "total_errors": self.errors,
            "average_latency_seconds": round(avg_latency, 3),
            "tool_usage": self.tool_calls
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


class ObservabilityCallback:
    """Callback handler with logging and metrics tracking."""
    
    def __init__(self, metrics: AgentMetrics, verbose: bool = True):
        self.metrics = metrics
        self.verbose = verbose
        self.current_response = ""
    
    def __call__(self, **kwargs):
        """Handle callback events from the agent."""
        data = kwargs.get("data", "")
        event_type = kwargs.get("event_type", "unknown")
        
        if self.verbose and data:
            timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
            print(f"{Colors.GREEN}{data}{Colors.RESET}", end="", flush=True)
        
        if data:
            self.current_response += data
        
        tool_name = kwargs.get("tool_name")
        if tool_name:
            self.metrics.record_tool_call(tool_name)
            if self.verbose:
                print(f"\n{Colors.YELLOW}🔧 Tool called: {tool_name}{Colors.RESET}")
    
    def reset_response(self):
        """Reset the current response buffer."""
        self.current_response = ""


class StructuredLogger:
    """Creates structured log entries for agent events."""
    
    def __init__(self, log_file: str = None):
        self.log_file = log_file
        self.logs = []
    
    def log(self, event_type: str, data: dict):
        """Create a structured log entry."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "event_type": event_type,
            "data": data
        }
        
        self.logs.append(entry)
        
        if self.log_file:
            with open(self.log_file, "a") as f:
                f.write(json.dumps(entry) + "\n")
        
        return entry
    
    def log_request(self, query: str):
        """Log an incoming request."""
        return self.log("request", {"query": query})
    
    def log_response(self, response: str, latency: float):
        """Log a response with metrics."""
        return self.log("response", {
            "response_length": len(response),
            "latency_seconds": latency
        })
    
    def log_error(self, error: str):
        """Log an error."""
        return self.log("error", {"message": error})
    
    def get_logs(self) -> list:
        """Get all log entries."""
        return self.logs


def main():
    load_dotenv()
    
    print("=== Lab 7 Challenge Solution: Agent Observability ===\n")
    
    metrics = AgentMetrics()
    logger = StructuredLogger()
    callback = ObservabilityCallback(metrics=metrics, verbose=True)
    
    system_prompt = """
    You are a helpful assistant. Answer questions concisely.
    When asked about calculations, show your work.
    """
    
    agent = Agent(
        system_prompt=system_prompt,
        callback_handler=callback
    )
    
    print("✅ Observable agent ready!\n")
    
    test_queries = [
        "What is 25 * 4?",
        "Explain photosynthesis in one sentence.",
        "What are three benefits of exercise?",
    ]
    
    print("=== Running Observable Tests ===\n")
    
    for i, query in enumerate(test_queries, 1):
        print(f"\n{Colors.CYAN}Query {i}: {query}{Colors.RESET}")
        print("-" * 50)
        
        logger.log_request(query)
        metrics.start_request()
        callback.reset_response()
        
        try:
            print(f"{Colors.GREEN}", end="")
            agent(query)
            print(f"{Colors.RESET}")
            
            estimated_tokens = len(callback.current_response) // 4
            latency = metrics.end_request(tokens_used=estimated_tokens)
            logger.log_response(callback.current_response, latency)
            
        except Exception as e:
            print(f"{Colors.RED}Error: {e}{Colors.RESET}")
            metrics.record_error()
            logger.log_error(str(e))
    
    metrics.print_summary()
    
    print(f"{Colors.MAGENTA}{'='*50}{Colors.RESET}")
    print(f"{Colors.MAGENTA}{Colors.BOLD}  STRUCTURED LOGS{Colors.RESET}")
    print(f"{Colors.MAGENTA}{'='*50}{Colors.RESET}")
    
    for log_entry in logger.get_logs():
        print(f"{Colors.DIM}{json.dumps(log_entry, indent=2)}{Colors.RESET}")


if __name__ == "__main__":
    main()
