# Todo Application Constitution

## Core Principles

### I. Command-Line Interface Focus
Console-based application with clear user interaction patterns; Support both interactive and batch modes; Text-based input/output with structured formatting for readability.

### II. In-Memory Storage Only
No external databases or file persistence; All data stored in application memory during runtime; Data loss on exit is acceptable for this phase; Focus on core functionality over persistence.

### III. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced; All features must have comprehensive test coverage before implementation.

### IV. Minimal Dependencies
Python standard library only; No external packages or frameworks; Leverage built-in modules for all functionality; Keep the application lightweight and portable.

### V. Clear User Experience
Intuitive command prompts and responses; Clear error messages and validation; Help system for all available commands; Consistent interface patterns across all features.

### VI. Security and Privacy
Claude Code cannot access environment variables, .env files, or secrets; Strict validation of all user inputs; No external API calls or network access; All data remains local to the application.

## Development Constraints
- Python standard library only (no pip dependencies)
- In-memory data structures only
- No file persistence or database connections
- No access to environment variables or secrets
- Console-based user interface only
- Phase I: Secret-free by design

## Quality Standards
- All code must follow Python PEP 8 style guidelines
- Comprehensive unit tests for all functionality
- Clear documentation for each function and class
- Error handling for all user inputs and edge cases
- Proper separation of concerns in code architecture

## Governance
All implementations must comply with these principles; No exceptions without constitution amendment; All features must be testable in isolation; Code reviews must verify compliance with all principles.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02