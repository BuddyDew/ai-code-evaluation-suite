export type Difficulty = "introductory" | "intermediate" | "advanced";
export type TestStatus = "passed" | "failed" | "error";

export interface TaskSummary {
  id: string;
  title: string;
  summary: string;
  difficulty: Difficulty;
  category: string;
  visible_test_count: number;
  hidden_test_count: number;
}

export interface Example {
  input: string;
  output: string;
  explanation: string | null;
}

export interface PublicTestCase {
  id: string;
  name: string;
  input: Record<string, unknown>;
  expected: unknown;
  expected_exception: string | null;
}

export interface PublicTask extends TaskSummary {
  instructions: string;
  function_name: string;
  signature: string;
  starter_code: string;
  time_limit_seconds: number;
  memory_limit_mb: number;
  examples: Example[];
  visible_tests: PublicTestCase[];
}

export interface TestResult {
  id: string;
  name: string;
  status: TestStatus;
  runtime_ms: number;
  message: string | null;
}

export interface EvaluationReport {
  evaluation_id: string;
  task_id: string;
  status: "completed";
  score: number;
  score_breakdown: {
    correctness: number;
    instruction_adherence: number;
    execution_signals: number;
  };
  passed: boolean;
  summary: string;
  visible_tests: TestResult[];
  hidden_test_summary: {
    passed: number;
    failed: number;
    total: number;
  };
  runtime_ms: number;
  stdout: string;
  stderr: string;
  feedback: Array<{
    code: string;
    message: string;
    severity: "info" | "warning" | "error";
  }>;
}
