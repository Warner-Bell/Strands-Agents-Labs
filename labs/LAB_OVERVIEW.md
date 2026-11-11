# Strands Agents - Lab Exercises Overview

> **2026 update:** this learning path has been expanded from 12 to 18
> labs. Labs 1-12 cover the fundamentals and have been updated for the
> current SDK (native Graph/Swarm/A2A multi-agent primitives, native
> OpenTelemetry observability, the Strands Evals SDK, native
> `strands.memory`, the Interventions framework, and modern MCP/streaming
> patterns). Labs 13-18 are entirely new, covering capability areas that
> didn't exist in earlier SDK versions: Hooks & Interrupts, Sandboxed
> Execution, Plugins & Interventions, Sessions & Snapshots, Bidirectional
> Streaming (voice), and a deep dive into the Strands Evals SDK.

## Complete Learning Path

This directory contains 18 comprehensive lab exercises that guide you through mastering Strands Agents from basic concepts to production deployment and the latest 2026-era SDK capabilities.

## Lab Structure

Each lab follows a consistent structure:
- **README.md**: Learning objectives and step-by-step walkthrough
- **Python Examples**: Working code demonstrating concepts
- **Challenge Files**: Fill-in-the-blank exercises to test your knowledge
- **Requirements**: Dependencies and prerequisites
- **Interactive Exercises**: Hands-on practice opportunities

## 🏆 Challenge Files

Each lab includes a `challenge_*.py` file with fill-in-the-blank exercises:

| Lab | Challenge File | Objective |
|-----|----------------|-----------|
| Lab 1 | `challenge_agent.py` | Build a "Study Buddy" agent |
| Lab 2 | `challenge_expert.py` | Create a "Recipe Chef" expert |
| Lab 3 | `challenge_providers.py` | Configure multiple model providers |
| Lab 4 | `challenge_tools.py` | Build custom unit conversion tools |
| Lab 5 | `challenge_aws.py` | Create a multi-service AWS agent |
| Lab 6 | `challenge_multi_agent.py` | Build a content creation team |
| Lab 7 | `challenge_observability.py` | Implement logging and metrics |
| Lab 8 | `challenge_best_practices.py` | Add production security features |
| Lab 9 | `challenge_memory.py` | Build a preferences agent with memory |
| Lab 10 | `challenge_mcp.py` | Connect to MCP documentation server |
| Lab 11 | `challenge_guardrails.py` | Implement safety guardrails |
| Lab 12 | `challenge_web_ui.py` | Build a research assistant web UI |

Labs 13-18 (added in the 2026 update) do not include challenge files -
they're new-capability walkthroughs rather than fill-in-the-blank
exercises. See each lab's README for its own step-by-step walkthrough.

**How to use challenges:**
1. Complete the main lab exercises first
2. Open the challenge file and read the objective
3. Replace all `_____` blanks with correct code
4. Run the file to test your solution
5. Compare with the main lab files if stuck

Each of Labs 1-12 ships a matching `challenge_*_solution.py` you can check
against once you've attempted the blanks yourself. (Labs 13-18 are
demonstration-style walkthroughs of newer capabilities and intentionally
have no fill-in-the-blank challenges.)

## Learning Path

### 🚀 [Lab 1: Getting Started](./lab-01-getting-started/)
**Duration**: 30 minutes  
**Focus**: Installation, basic setup, first agent creation
- Environment setup and installation
- Creating your first Strands agent
- Understanding the basic architecture
- Interactive conversation patterns

### 🎯 [Lab 2: Creating Specialized Agents](./lab-02-creating-agents/)
**Duration**: 45 minutes  
**Focus**: System prompts and domain specialization
- Understanding system prompts
- Creating domain expert agents
- Comparing generic vs specialized responses
- Prompt engineering best practices

### 🔄 [Lab 3: Model Provider Integration](./lab-03-model-providers/)
**Duration**: 60 minutes  
**Focus**: Multi-provider support and configuration
- AWS Bedrock, Anthropic, OpenAI, Ollama setup
- Provider comparison and selection
- Cost and performance optimization
- Switching providers without code changes

### 🛠️ [Lab 4: Tool Integration](./lab-04-tool-integration/)
**Duration**: 90 minutes  
**Focus**: Extending agents with external capabilities
- Built-in HTTP request tools
- Custom Python tool development
- Model Context Protocol (MCP) servers
- Tool composition and orchestration

### ☁️ [Lab 5: AWS Services Integration](./lab-05-aws-integration/)
**Duration**: 60 minutes  
**Focus**: Cloud service integration
- AWS credentials and permissions
- S3 bucket operations
- DynamoDB queries
- Multi-service AWS agents

### 🤝 [Lab 6: Agent-to-Agent Communication](./lab-06-agent-communication/)
**Duration**: 75 minutes  
**Focus**: Multi-agent systems and collaboration
- Native Graph and Swarm orchestration
- A2A protocol and architecture
- Agent specialization and delegation
- Building collaborative workflows
- Distributed system patterns

### 📊 [Lab 7: Observability and Evaluation](./lab-07-observability/)
**Duration**: 90 minutes  
**Focus**: Monitoring and performance measurement
- Native OpenTelemetry tracing
- Strands Evals SDK introduction
- Langfuse and Ragas integration
- Performance monitoring dashboards

### 🏭 [Lab 8: Production Best Practices](./lab-08-best-practices/)
**Duration**: 120 minutes  
**Focus**: Production deployment and maintenance
- Security implementation
- Performance optimization
- Container and Kubernetes deployment
- Monitoring and maintenance strategies

### 🧠 [Lab 9: Memory & Persistence](./lab-09-memory-persistence/)
**Duration**: 60 minutes  
**Focus**: Stateful agents with memory
- mem0_memory tool integration
- Storing and retrieving user information
- Personalized agent experiences
- Cross-session persistence

### 🔌 [Lab 10: MCP Server Integration](./lab-10-mcp-integration/)
**Duration**: 75 minutes  
**Focus**: External data via Model Context Protocol
- MCP architecture and benefits
- Connecting to MCP servers
- Auto-discovered tools
- AWS Documentation server integration

### 🛡️ [Lab 11: Guardrails & Safety](./lab-11-guardrails/)
**Duration**: 90 minutes  
**Focus**: Safe and compliant AI agents
- Input validation and sanitization
- PII detection and redaction
- Prompt injection prevention
- Content filtering and safety

### 🌐 [Lab 12: Web UI for Agents](./lab-12-web-ui/)
**Duration**: 75 minutes  
**Focus**: Building web interfaces with Streamlit
- Basic chat interface implementation
- Streaming responses for better UX (sync `callback_handler` and async `stream_async`)
- Tool usage display in the UI
- Sidebar controls and configuration
- Production deployment considerations

### 🪝 [Lab 13: Hooks & Interrupts](./lab-13-hooks-interrupts/) — *new in 2026*
**Duration**: 60 minutes
**Focus**: Fine-grained interception of the agent loop
- Registering hooks (`add_hook`, `HookProvider`)
- Cancelling a tool call from inside a hook
- Human-in-the-loop pause/resume via interrupts

### 📦 [Lab 14: Sandboxed Execution](./lab-14-sandbox/) — *new in 2026*
**Duration**: 45 minutes
**Focus**: Safe execution of shell commands and code
- Configuring `DockerSandbox`
- Auto-vended `sandbox_shell` / `sandbox_file_editor` tools
- Seeding and verifying sandbox state from your own code

### 🧩 [Lab 15: Plugins & Interventions](./lab-15-plugins-interventions/) — *new in 2026*
**Duration**: 75 minutes
**Focus**: Packaged capabilities and policy-based authorization
- Skills (progressive disclosure of reference knowledge)
- Steering (just-in-time behavioral guidance)
- Cedar-based, role-aware tool authorization

### 💾 [Lab 16: Sessions & Snapshots](./lab-16-sessions-snapshots/) — *new in 2026*
**Duration**: 60 minutes
**Focus**: Persisting and restoring agent state
- Automatic persistence with `FileSessionManager`
- Manual checkpointing, rollback, and conversation branching with Snapshots

### 🎙️ [Lab 17: Bidirectional Streaming / Voice Agents](./lab-17-bidirectional-streaming/) — *new in 2026*
**Duration**: 60 minutes
**Focus**: Real-time voice and text streaming conversations
- `BidiAgent` vs. the standard request-response `Agent`
- Text-only and full voice (microphone/speaker) demos
- Concurrent tool execution and natural interruption handling

### 🧪 [Lab 18: Strands Evals Deep Dive](./lab-18-strands-evals-deep-dive/) — *new in 2026*
**Duration**: 75 minutes
**Focus**: Deeper agent evaluation and adversarial safety testing
- Deterministic evaluators for fast CI regression checks
- Trajectory evaluation of tool-usage sequences
- Automated red-teaming with adversarial attack strategies

## Prerequisites

### System Requirements
- Python 3.10 or higher
- 8GB RAM minimum (16GB recommended for local models)
- Internet connection for cloud providers
- Terminal/command line access

### Accounts and Keys (Optional)
- AWS account with configured CLI
- Anthropic API key
- OpenAI API key
- Langfuse account

### Knowledge Prerequisites
- Basic Python programming
- Understanding of APIs and HTTP
- Familiarity with command line tools
- Basic cloud computing concepts

## Quick Start

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Tech-Star1/Strands-Agents-Labs.git
   cd Strands-Agents-Labs/labs
   ```

2. **Set up environment (ONE TIME - from labs root directory)**:
   ```bash
   # Create virtual environment in labs root
   python3 -m venv strands-venv
   
   # Activate it (Linux/macOS/WSL)
   source strands-venv/bin/activate
   
   # Or on Windows
   strands-venv\Scripts\activate
   
   # Install all dependencies
   pip install -r requirements.txt
   ```

3. **Choose your starting point**:
   - **Complete beginner**: Start with Lab 1
   - **Have AI experience**: Start with Lab 2
   - **Want specific topics**: Jump to relevant labs

4. **Run labs from the labs root directory**:
   ```bash
   # Stay in /labs directory, run lab files directly
   python lab-01-getting-started/basic_agent.py
   python lab-02-creating-agents/ai_expert.py
   # etc.
   ```

5. **Read each lab's README for detailed walkthrough**:
   - Open `lab-XX-name/README.md` for step-by-step instructions
   - Each README explains concepts and provides guidance
   - Run the lab files from the labs root directory

## Learning Outcomes

After completing all labs, you will be able to:

### Technical Skills
- ✅ Create and deploy Strands agents
- ✅ Integrate with multiple AI providers
- ✅ Build custom tools and MCP servers
- ✅ Implement AWS service integration
- ✅ Design multi-agent systems with native Graph/Swarm/A2A primitives
- ✅ Monitor agents with native OpenTelemetry and evaluate them with the Strands Evals SDK
- ✅ Deploy production-ready systems
- ✅ Build web interfaces for agents (sync and async streaming)
- ✅ Intercept and control agent behavior with Hooks and Interrupts
- ✅ Run agent-generated code and commands safely with Sandboxes
- ✅ Package reusable capabilities with Plugins and enforce policy with Interventions
- ✅ Persist and restore agent state with Sessions and Snapshots
- ✅ Build real-time voice/text conversational agents with Bidirectional Streaming
- ✅ Red-team agents for adversarial safety issues

### Practical Applications
- 🎯 Domain-specific AI assistants
- 🔧 Tool-enhanced agents for external data
- ☁️ Cloud-integrated business applications
- 🤖 Multi-agent collaborative systems (deterministic pipelines, autonomous swarms, cross-process A2A)
- 📈 Monitored and rigorously evaluated AI solutions
- 🗣️ Real-time voice assistants
- 🔒 Policy-governed, human-in-the-loop agent workflows

## Lab Dependencies

```
Lab 1 (Getting Started)
  ↓
Lab 2 (Creating Agents) ← Independent concepts
  ↓
Lab 3 (Model Providers) ← Independent concepts
  ↓
Lab 4 (Tool Integration) ← Builds on Labs 1-3
  ↓
Lab 5 (AWS Integration) ← Builds on Lab 4
  ↓
Lab 6 (Agent Communication) ← Builds on Labs 4-5
  ↓
Lab 7 (Observability) ← Builds on all previous
  ↓
Lab 8 (Best Practices) ← Builds on all previous
  ↓
Lab 9 (Memory) ← Builds on Labs 1-4
  ↓
Lab 10 (MCP Integration) ← Builds on Labs 1-4
  ↓
Lab 11 (Guardrails) ← Builds on all previous
  ↓
Lab 12 (Web UI) ← Builds on Labs 1-4
  ↓
Lab 13 (Hooks & Interrupts) ← Builds on Labs 1, 4
  ↓
Lab 14 (Sandbox) ← Builds on Lab 4, Lab 13 (hooks)
  ↓
Lab 15 (Plugins & Interventions) ← Builds on Lab 11, Lab 13
  ↓
Lab 16 (Sessions & Snapshots) ← Builds on Lab 1, Lab 9 (contrast with memory)
  ↓
Lab 17 (Bidirectional Streaming) ← Builds on Lab 3, Lab 4
  ↓
Lab 18 (Strands Evals Deep Dive) ← Builds on Lab 7, Lab 11
```

## Support and Resources

### Documentation
- [Complete Guide](../Docs/Strands_Agents_Complete_Guide.md)
- [Official Strands Documentation](https://strandsagents.com)
- [AWS Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)

### Community
- [GitHub Issues](https://github.com/Tech-Star1/Strands-Agents-Labs/issues)
- [GitHub Discussions](https://github.com/Tech-Star1/Strands-Agents-Labs/discussions)

### Getting Help
1. Check the lab README for troubleshooting
2. Review the complete guide for detailed explanations
3. Search existing GitHub issues
4. Create a new issue with detailed error information

## Troubleshooting

### Virtual Environment Issues

**Problem**: Packages not found or import errors
```bash
# Solution: Ensure venv is activated
source strands-venv/bin/activate  # Linux/macOS/WSL
strands-venv\Scripts\activate      # Windows

# Verify activation - you should see (strands-venv) in your prompt
```

**Problem**: Conflicting dependencies or broken environment
```bash
# Solution: Recreate the virtual environment
deactivate                          # Exit current venv
rm -rf strands-venv                 # Remove old venv
python3 -m venv strands-venv        # Create fresh venv
source strands-venv/bin/activate    # Activate it
pip install -r requirements.txt     # Reinstall everything
```

**Problem**: Lab-specific package missing
```bash
# Solution: Check lab README for required packages
# Each lab lists its requirements at the top of the walkthrough
# Install missing packages manually:
pip install package-name
```

### AWS Credentials Issues

**Problem**: "Unable to locate credentials" error
```bash
# Solution 1: Configure AWS CLI
aws configure

# Solution 2: Set environment variables
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
export AWS_DEFAULT_REGION=us-east-1

# Solution 3: Use .env file (recommended)
# Create .env in /labs directory with:
# AWS_ACCESS_KEY_ID=your_key
# AWS_SECRET_ACCESS_KEY=your_secret
# AWS_DEFAULT_REGION=us-east-1
```

### Common Errors

**Problem**: "ModuleNotFoundError: No module named 'strands'"
- Ensure virtual environment is activated
- Run `pip install strands-agents strands-agents-tools`

**Problem**: Lab file not found when running from /labs
- Verify you're in the `/labs` root directory: `pwd`
- Use correct path: `python lab-01-getting-started/basic_agent.py`

**Problem**: Permission denied on Windows
- Run terminal as Administrator
- Or use: `python -m pip install` instead of `pip install`

## Contributing

Found an issue or want to improve a lab?
1. Fork the repository
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

These labs are part of the Strands Agents project and are licensed under the Apache License 2.0.

---

**Ready to start?** Begin with [Lab 1: Getting Started](./lab-01-getting-started/) and work your way through the complete learning path!
