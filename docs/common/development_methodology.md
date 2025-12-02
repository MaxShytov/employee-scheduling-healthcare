# AI-Assisted Development Methodology

A structured approach to working with AI agents on complex development tasks using a phased workflow.

## Core Principles

The methodology separates complex tasks into distinct phases, each handled in a fresh context:

- **Research Phase:**
  Agent studies the codebase and records findings (bug location, dependencies) in `research.md`

- **Plan Phase:**
  A new agent reads `research.md` and creates a plan (specific changes, tests, execution order)

- **Implementation Phase:**
  The final agent reads the plan and executes items one by one

## Project Preparation

**First step** — create an `_ai_context/` folder in the project root with the following files:

`ARCHITECTURE.md` — brief description of project architecture (no more than 500 lines). Include Django application structure, main models, relationships between components.

`CURRENT_TASK.md` — file for the current task. Record research phase results and the plan here.

`CONVENTIONS.md` — your code conventions, naming, structure. This avoids explaining the same things repeatedly.

## Prompt Library

## Workflow for Each Task

### Phase 1: Research (separate chat)

Open a new chat and give a task like:

#### Version 1
```prompt
Study files 
- docs/common/ARCHITECTURE.md
- docs/common/CONVENTION.md
- other files relateted to this task
...
 and find how the order status logic is currently implemented. Record results in `_ai_context/CURRENT_TASK.md` in the Research section.
```

#### Version 2
```prompt
Study the files:
- Project_Guide.md
- CLAUDE.md
- .vscode/_ai_context/ARCHITECTURE.md

and find how **route logic (Routes and Route Stops)** is currently implemented.

Including:
1. Which Django applications are involved and which files in them.
2. Which Flutter application modules participate in this.

Record results in `_ai_context/ROUTE_OPTIMIZATION_CURRENT_TASK.md` in the Research section.
```

**Important:** Add only relevant files via @ in VS Code — not the entire project. For a task on **order status workflow**, these would be specific models, serializers, views.

After receiving results — review the research. If something is inaccurate or missing, correct it manually.

### Phase 2: Plan (new chat)

Close the previous chat. Open a new one. Say:

```prompt
Read 
`docs/CURRENT_TASK.md` (Research section)
 `_docs/common/ARCHITECTURE.md`
 `docs/common/CONVENTION.md`
Create an implementation plan for WhatsApp Chat Bot Implementation. Record the plan in CURRENT_TASK.md in the Plan section.

The plan should contain:
1. Specific changes in specific files
2. Execution order
3. How to verify each execution item
4. What tests to write
```

Review the plan again before moving to implementation.

### Phase 3: Implementation (new chat)

Another new chat.

```prompt
Read the plan in `.claude/CURRENT_TASK.md`.
.claude/ARCHITECTURE.md
SYSTEM_PROMPT.md
.claude/README.md

Execute item:
PHASE 1: [Specific Phase Name] (Foundation)

After implementation:
1. Tell me how to verify the results of these changes
2. In the file `.claude/CURRENT_TASK.md`:
   1. Make a note of exactly what you did and how
   2. Write a description for users - how to use it
3. If the project architecture was changed, update the `.claude/ARCHITECTURE.md` file
```

Execute one item at a time. After each item — verify the result, commit if everything is ok.

### Phase 4: Test and Documentation

After implementation is complete:

```prompt
Read the implementation notes in `_ai_context/CURRENT_TASK.md`.

1. Write comprehensive tests for all changes made
2. Update relevant documentation
3. Create a summary of what was implemented and how to use it
4. Mark the task as complete in CURRENT_TASK.md
```

## Benefits of This Approach

1. **Fresh Context:** Each phase starts with a clean slate, avoiding context pollution
2. **Documented Progress:** All research and decisions are recorded for future reference
3. **Incremental Verification:** Each step is verified before moving to the next
4. **Reproducibility:** The documented approach can be followed by team members
5. **Quality Control:** Review points between phases catch issues early

## File Structure Example

```
project_root/
├── _ai_context/
│   ├── ARCHITECTURE.md      # Project architecture overview
│   ├── CONVENTIONS.md       # Code conventions and standards
│   ├── CURRENT_TASK.md      # Active task research and plan
│   └── [FEATURE]_TASK.md    # Feature-specific task files
```

## Task File Template

```markdown
# Task: [Task Name]

## Research

### Findings
- [Key finding 1]
- [Key finding 2]

### Files Involved
- `path/to/file1.py` - [description]
- `path/to/file2.py` - [description]

### Dependencies
- [Dependency 1]
- [Dependency 2]

## Plan

### Phase 1: [Phase Name]
- [ ] Step 1
- [ ] Step 2

### Phase 2: [Phase Name]
- [ ] Step 1
- [ ] Step 2

## Implementation Notes

### Completed
- [x] [What was done]

### How to Verify
1. [Verification step 1]
2. [Verification step 2]

### User Documentation
[How to use the new feature]
```
