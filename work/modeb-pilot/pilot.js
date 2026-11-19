#!/usr/bin/env node
/**
 * ModeB Persistent Runner Pilot Test
 * Tests idempotency, claim race protection, restart recovery, route failure handling
 * Uses free routes only: OpenRouter, Coarena, Opencode
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

// Configuration
const WORK_DIR = path.join(__dirname, 'modeb-pilot');
const IDEMPOTENCY_DIR = path.join(WORK_DIR, 'idempotency');
const CLAIMS_DIR = path.join(WORK_DIR, 'claims');
const RESULTS_DIR = path.join(WORK_DIR, 'results');
const STATE_FILE = path.join(WORK_DIR, 'runner-state.json');

// Ensure directories exist
[WORK_DIR, IDEMPOTENCY_DIR, CLAIMS_DIR, RESULTS_DIR].forEach(dir => {
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
});

// Clear test artifacts for clean runs
function clearTestArtifacts() {
  [IDEMPOTENCY_DIR, CLAIMS_DIR, RESULTS_DIR].forEach(dir => {
    if (fs.existsSync(dir)) {
      fs.readdirSync(dir).forEach(file => {
        fs.unlinkSync(path.join(dir, file));
      });
    }
  });
  if (fs.existsSync(STATE_FILE)) fs.unlinkSync(STATE_FILE);
}

// Free route providers (simulated for pilot)
const FREE_ROUTES = [
  { name: 'openrouter-nemotron', priority: 1, available: true },
  { name: 'openrouter-gemma', priority: 2, available: true },
  { name: 'coarena-claude', priority: 3, available: true },
  { name: 'coarena-gemini', priority: 4, available: true },
  { name: 'opencode-deepseek', priority: 5, available: true },
  { name: 'opencode-nemotron', priority: 6, available: true },
];

// Task definition
const TASK = {
  id: 'verify-zero-dash-h17',
  description: 'Verify zero-dash (no em-dash/en-dash) in H17 staged manuscript',
  targetFile: path.join(__dirname, '..', '..', 'work', 'topics', 'history-modern', 'avd', 'staging-h17', '17-great-revolt-1857.staged.html'),
  expectedResult: { emDashes: 0, enDashes: 0, pass: true }
};

// Generate idempotency key from task + input hash
function generateIdempotencyKey(task, inputHash) {
  return crypto.createHash('sha256').update(`${task.id}:${inputHash}`).digest('hex').substring(0, 16);
}

// Generate claim key - shared across workers for same task (mutual exclusion)
function generateClaimKey(taskId) {
  return crypto.createHash('sha256').update(`claim:${taskId}`).digest('hex').substring(0, 16);
}

// Read file and compute hash
function readFileWithHash(filePath) {
  const content = fs.readFileSync(filePath, 'utf-8');
  const hash = crypto.createHash('sha256').update(content).digest('hex');
  return { content, hash };
}

// Simulate worker execution via free route
async function executeTaskViaRoute(route, task, idempotencyKey) {
  console.log(`  [${route.name}] Executing task: ${task.id}`);
  
  // Simulate route availability check
  if (!route.available) {
    throw new Error(`Route ${route.name} unavailable`);
  }
  
  // Simulate rate limiting (10% chance)
  if (Math.random() < 0.1) {
    throw new Error(`Route ${route.name} rate limited`);
  }
  
  // Read target file
  const { content, hash } = readFileWithHash(task.targetFile);
  
  // Verify zero-dash
  const emDashes = (content.match(/—/g) || []).length;
  const enDashes = (content.match(/–/g) || []).length;
  
  const result = {
    taskId: task.id,
    route: route.name,
    idempotencyKey,
    inputHash: hash,
    emDashes,
    enDashes,
    pass: emDashes === 0 && enDashes === 0,
    timestamp: new Date().toISOString(),
    workerId: process.env.WORKER_ID || `worker-${process.pid}`
  };
  
  // Simulate processing delay
  await new Promise(r => setTimeout(r, 50 + Math.random() * 100));
  
  return result;
}

// Save result with idempotency key
function saveResult(result) {
  const resultPath = path.join(RESULTS_DIR, `${result.idempotencyKey}.json`);
  fs.writeFileSync(resultPath, JSON.stringify(result, null, 2));
  return resultPath;
}

// Load existing result by idempotency key
function loadResult(idempotencyKey) {
  const resultPath = path.join(RESULTS_DIR, `${idempotencyKey}.json`);
  if (fs.existsSync(resultPath)) {
    return JSON.parse(fs.readFileSync(resultPath, 'utf-8'));
  }
  return null;
}

// Claim a task (atomic file creation)
function claimTask(taskId, workerId) {
  const claimKey = generateClaimKey(taskId);
  const claimPath = path.join(CLAIMS_DIR, `${claimKey}.claim`);
  
  try {
    // Atomic write with exclusive flag
    fs.writeFileSync(claimPath, JSON.stringify({
      taskId,
      workerId,
      claimKey,
      timestamp: new Date().toISOString()
    }), { flag: 'wx' }); // wx = write exclusive (fails if exists)
    return { success: true, claimKey, claimPath };
  } catch (e) {
    if (e.code === 'EEXIST') {
      const existing = JSON.parse(fs.readFileSync(claimPath, 'utf-8'));
      return { success: false, claimKey, existingWorker: existing.workerId };
    }
    throw e;
  }
}

// Release claim
function releaseClaim(claimPath) {
  if (fs.existsSync(claimPath)) fs.unlinkSync(claimPath);
}

// Load runner state
function loadState() {
  if (fs.existsSync(STATE_FILE)) {
    return JSON.parse(fs.readFileSync(STATE_FILE, 'utf-8'));
  }
  return { completedTasks: [], processedIdempotencyKeys: [] };
}

// Save runner state
function saveState(state) {
  fs.writeFileSync(STATE_FILE, JSON.stringify(state, null, 2));
}

// Core runner function (without test orchestration)
async function runTask(workerId, skipIdempotencyCheck = false) {
  process.env.WORKER_ID = workerId;
  console.log(`  Worker ID: ${workerId}`);
  
  // Load state
  const state = loadState();
  
  // Check if task already completed (idempotency)
  const { content, hash } = readFileWithHash(TASK.targetFile);
  const idempotencyKey = generateIdempotencyKey(TASK, hash);
  console.log(`  Idempotency key: ${idempotencyKey}`);
  
  // Check for existing result (unless skipped)
  if (!skipIdempotencyCheck) {
    const existingResult = loadResult(idempotencyKey);
    if (existingResult) {
      console.log(`  [IDEMPOTENCY] Result already exists - skipping duplicate work`);
      return { success: true, idempotent: true, result: existingResult, idempotencyKey };
    }
  }
  
  // Try to claim task
  console.log(`  [CLAIM] Attempting to claim task...`);
  const claimResult = claimTask(TASK.id, workerId);
  
  if (!claimResult.success) {
    console.log(`  [CLAIM RACE] Task already claimed by: ${claimResult.existingWorker}`);
    return { success: false, reason: 'claim_race', claimant: claimResult.existingWorker };
  }
  
  console.log(`  [CLAIM] Successfully claimed (key: ${claimResult.claimKey})`);
  
  try {
    // Try routes in priority order
    let result = null;
    let lastError = null;
    
    for (const route of FREE_ROUTES.sort((a, b) => a.priority - b.priority)) {
      try {
        result = await executeTaskViaRoute(route, TASK, idempotencyKey);
        console.log(`  [ROUTE] Success via ${route.name}`);
        break;
      } catch (e) {
        lastError = e;
        console.log(`  [ROUTE] Failed via ${route.name}: ${e.message}`);
        route.available = false;
      }
    }
    
    if (!result) {
      throw new Error(`All free routes failed. Last error: ${lastError?.message}`);
    }
    
    // Save result
    saveResult(result);
    console.log(`  [RESULT] Saved with idempotency key: ${idempotencyKey}`);
    
    // Update state
    state.completedTasks.push(TASK.id);
    state.processedIdempotencyKeys.push(idempotencyKey);
    saveState(state);
    
    // Verify result
    console.log(`  [VERIFICATION] em-dashes: ${result.emDashes}, en-dashes: ${result.enDashes}, PASS: ${result.pass}`);
    
    if (!result.pass) {
      throw new Error('Zero-dash verification FAILED');
    }
    
    console.log(`  ✓ Zero-dash verification PASSED`);
    return { success: true, idempotent: false, result, idempotencyKey };
    
  } finally {
    releaseClaim(claimResult.claimPath);
    console.log(`  [CLAIM] Released claim`);
  }
}

// Test 1: Claim Race (run first, before any results exist)
async function testClaimRace() {
  console.log('\n=== Test 1: Claim Race Protection ===');
  clearTestArtifacts();
  
  const worker1 = 'worker-race-1';
  const worker2 = 'worker-race-2';
  
  // Both workers try to claim simultaneously (simulated)
  process.env.WORKER_ID = worker1;
  const claim1 = claimTask(TASK.id, worker1);
  
  process.env.WORKER_ID = worker2;
  const claim2 = claimTask(TASK.id, worker2);
  
  const success = claim1.success && !claim2.success;
  
  if (success) {
    console.log('  ✓ CLAIM RACE PROTECTION VERIFIED: Only one worker got the claim');
    releaseClaim(claim1.claimPath);
    return true;
  } else {
    console.log('  ✗ CLAIM RACE PROTECTION FAILED');
    if (claim1.success) releaseClaim(claim1.claimPath);
    if (claim2.success) releaseClaim(claim2.claimPath);
    return false;
  }
}

// Test 2: Main Pilot + Idempotency
async function testMainPilot() {
  console.log('\n=== Test 2: Main Pilot + Idempotency ===');
  clearTestArtifacts();
  
  // First run
  const result1 = await runTask('worker-main-1');
  if (!result1.success) return false;
  
  // Second run (should be idempotent)
  const result2 = await runTask('worker-main-2');
  if (!result2.success || !result2.idempotent) {
    console.log('  ✗ IDEMPOTENCY FAILED: Second run did not detect existing result');
    return false;
  }
  
  console.log('  ✓ IDEMPOTENCY VERIFIED: Duplicate work skipped');
  return true;
}

// Test 3: Restart Recovery
async function testRestartRecovery() {
  console.log('\n=== Test 3: Restart Recovery ===');
  // Don't clear - use existing state/results from main pilot
  
  // Simulate process restart with new worker
  const result = await runTask('worker-restart');
  
  if (result.success && result.idempotent) {
    console.log('  ✓ RESTART RECOVERY VERIFIED: New process detected existing result');
    return true;
  } else {
    console.log('  ✗ RESTART RECOVERY FAILED');
    return false;
  }
}

// Test 4: Route Failure Handling
async function testRouteFailure() {
  console.log('\n=== Test 4: Route Failure Graceful Degradation ===');
  clearTestArtifacts();
  
  // Disable first two routes, keep third
  const originalAvailability = FREE_ROUTES.map(r => r.available);
  FREE_ROUTES.forEach((r, i) => r.available = (i === 2)); // Only coarena-claude
  
  const result = await runTask('worker-route-fail');
  
  // Restore
  FREE_ROUTES.forEach((r, i) => r.available = originalAvailability[i]);
  
  if (result.success) {
    console.log('  ✓ ROUTE FAILURE HANDLING VERIFIED: Fell back to available route');
    return true;
  } else {
    console.log('  ✗ ROUTE FAILURE HANDLING FAILED');
    return false;
  }
}

// Main
async function main() {
  const results = {
    timestamp: new Date().toISOString(),
    pilot: 'modeb-persistent-runner',
    tests: {}
  };
  
  // Run tests in order
  results.tests.claimRace = await testClaimRace();
  results.tests.mainPilot = await testMainPilot();
  results.tests.restartRecovery = await testRestartRecovery();
  results.tests.routeFailure = await testRouteFailure();
  
  // Summary
  console.log('\n=== PILOT TEST SUMMARY ===');
  console.log(`Claim race protection: ${results.tests.claimRace ? 'PASS' : 'FAIL'}`);
  console.log(`Main pilot + idempotency: ${results.tests.mainPilot ? 'PASS' : 'FAIL'}`);
  console.log(`Restart recovery: ${results.tests.restartRecovery ? 'PASS' : 'FAIL'}`);
  console.log(`Route failure handling: ${results.tests.routeFailure ? 'PASS' : 'FAIL'}`);
  
  const allPassed = Object.values(results.tests).every(v => v === true);
  results.overall = allPassed ? 'RUNNER_AVAILABLE' : 'RUNNER_UNAVAILABLE';
  
  console.log(`\nOverall: ${allPassed ? 'ALL TESTS PASSED' : 'SOME TESTS FAILED'}`);
  console.log(`Runner status: ${results.overall}`);
  
  // Save summary
  fs.writeFileSync(
    path.join(WORK_DIR, 'pilot-results.json'),
    JSON.stringify(results, null, 2)
  );
  
  process.exit(allPassed ? 0 : 1);
}

main().catch(e => {
  console.error('Pilot failed:', e);
  process.exit(1);
});