# Quickstart: Skills Documentation

## Overview

This documentation provides the skill definition for creating the todo application. The todo application is a command-line interface tool that allows users to manage tasks with in-memory storage.

## Skills Directory Structure

The skills documentation is organized in the following directory structure:

```
todo_app_skill/
└── skills/
    └── skills.md        # Skills documentation file
```

## Using the Todo Application Skill

The todo application skill provides the following functionality:

### Core Features
- Add tasks to an in-memory todo list
- View all tasks
- Mark tasks as completed
- Support for task priorities (high, medium, low)

### Technical Constraints
- Built using Python standard library only (no external dependencies)
- In-memory storage only (no persistence)
- Command-line interface only
- No access to environment variables or secrets

### Getting Started
1. Ensure Python 3.8+ is installed
2. Create the application structure following the documented architecture
3. Implement the CLI interface with the specified commands
4. Test functionality according to the specification

## Security Notes

The todo application follows strict security guidelines:
- No access to .env files or secret files
- No external API calls
- All data remains local to the application
- No network access required