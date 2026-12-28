---
name: analyze-codebase
description: Maps an unfamiliar folder and summarises its structure and entry points.
context: fork
allowed-tools: Read, Grep, Glob
disallowed-tools: Write, Edit
argument-hint: "[folder to analyse]"
---
Explore the folder given. List the entry points, the main modules and how they
connect. Return a summary of at most 20 lines.
