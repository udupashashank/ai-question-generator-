// Test JavaScript regex patterns with actual backend output

const testLines = [
    'Q.01 | a | Explain the fundamental concepts and principles of Module 1  | L2  | 07',
    '     | b | Apply Module 1 concepts to solve real-world problems        | L3  | 08',
    '                                   OR',
    'Module-1                                    | BL  | Marks'
];

const pipeMatch_pattern = /^Q\.(\d+)\s*\|\s*([abc])\s*\|\s*(.+?)\s*\|\s*(L\d+)\s*\|\s*(\d+)$/i;
const contPipeMatch_pattern = /^\s*\|\s*([abc])\s*\|\s*(.+?)\s*\|\s*(L\d+)\s*\|\s*(\d+)$/i;
const moduleMatch_pattern = /Module-\d+/i;
const orMatch_pattern = /^OR$/i;

for (const rawLine of testLines) {
    const line = rawLine.trim();
    console.log(`\nLine: "${line}"`);
    
    if (line.match(moduleMatch_pattern)) {
        console.log('  ✅ Module header');
        continue;
    }
    
    if (line.match(orMatch_pattern)) {
        console.log('  ✅ OR separator');
        continue;
    }
    
    const m1 = line.match(pipeMatch_pattern);
    if (m1) {
        console.log(`  ✅ Question: Q#${m1[1]} Part:${m1[2]} Text:"${m1[3].substring(0, 30)}..." Bloom:${m1[4]} Marks:${m1[5]}`);
        continue;
    }
    
    const m2 = line.match(contPipeMatch_pattern);
    if (m2) {
        console.log(`  ✅ Continuation: Part:${m2[1]} Text:"${m2[2].substring(0, 30)}..." Bloom:${m2[3]} Marks:${m2[4]}`);
        continue;
    }
    
    console.log('  ❌ NO MATCH');
}
