const fs = require('fs');
const content = fs.readFileSync('history/book/src/17-great-revolt-1857.html', 'utf-8');

// Find all stroke-width=1 contexts
const lines = content.split('\n');
lines.forEach((line, i) => {
  if (line.includes('stroke-width="1"')) {
    console.log('Line', i+1, ':', line.trim().substring(0, 200));
  }
});