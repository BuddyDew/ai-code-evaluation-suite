import type { components } from "./generated/api";

type Schemas = components["schemas"];

export type Difficulty = Schemas["TaskSummary"]["difficulty"];
export type TestStatus = Schemas["TestResult"]["status"];

export type TaskSummary = Schemas["TaskSummary"];
export type Example = Schemas["Example"];
export type PublicTestCase = Schemas["PublicTestCase"];
export type PublicTask = Schemas["PublicTask"];
export type EvaluationRequest = Schemas["EvaluationRequest"];
export type TestResult = Schemas["TestResult"];
export type ScoreBreakdown = Schemas["ScoreBreakdown"];
export type HiddenTestSummary = Schemas["HiddenTestSummary"];
export type FeedbackItem = Schemas["FeedbackItem"];
export type EvaluationReport = Schemas["EvaluationReport"];

export type { components, operations, paths } from "./generated/api";
