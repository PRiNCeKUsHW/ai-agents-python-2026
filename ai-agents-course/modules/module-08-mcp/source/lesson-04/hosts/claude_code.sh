# Claude Code: add servers from the terminal (scope: just you, this project)
claude mcp add notes -- uv run --directory /Users/riya/mcp/lesson-03 python notes_server.py
claude mcp add files -- npx -y @modelcontextprotocol/server-filesystem ~/Documents/course
claude mcp list                     # what is connected, and is it healthy?

# A remote server over HTTP (lesson 5), with a token from an environment variable
claude mcp add --transport http notes-remote https://notes.example.com/mcp \
  --header "Authorization: Bearer $NOTES_TOKEN"
