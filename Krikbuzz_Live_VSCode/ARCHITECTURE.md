# Architecture

```text
Browser (HTML/CSS/JavaScript)
          |
          | HTTP / JSON
          v
       Flask app
       /   |    \
      v    v     v
 Match API  Prediction API  Chat API
      \       |       /
       \      v      /
         SQLite DB
```

## Data model
- `Delivery`: over, ball, batter, bowler, runs, event.
- `Prediction`: username, predicted winner, creation timestamp.
- `FanMessage`: username, message, creation timestamp.

## Design choices and trade-offs
- Flask keeps the demo small and easy to run.
- SQLite avoids external database setup; it is suitable for a local prototype.
- The browser polls match state every five seconds for simple updates.
- Ball outcomes are simulated; this is not a live data integration.
- Commentary is deterministic and based on match state, not a connected LLM.
