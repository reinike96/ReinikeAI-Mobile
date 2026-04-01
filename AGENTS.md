# AGENTS.md - Subagent Configuration

This file defines subagents for specialized tasks.

---

## Vision Agent

Multimodal agent for image analysis using MiMo V2 Omni Free.

### Configuration
```yaml
name: vision
model: mimo-v2-omni-free
provider: opencode
```

### Capabilities
- Analyze screenshots
- Read text from images
- Identify UI elements
- Describe visual content

### When to Use
Delegate to Vision agent when:
- User sends a photo for analysis
- Screenshot needs visual interpretation
- Text needs to be read from screen
- UI elements need to be identified

### Example Delegation
```
Task: "Analyze this screenshot and describe what you see"
Agent: vision
Input: screenshot image
Output: Visual description
```

---

## Agent Hierarchy

```
build (glm-5)
└── vision (mimo-v2-omni-free)
```

- **build**: Main agent for planning and coordination
- **vision**: Specialized agent for image analysis
