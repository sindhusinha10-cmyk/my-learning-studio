// Public entry point for the six-workspace Studio v2 shell.
// App.jsx loads this module lazily behind the /studio-v2 route.
export { default } from './StudioShell.jsx';
export { default as StudioShell } from './StudioShell.jsx';
export { default as Workspaces, WORKSPACES } from './Workspaces.jsx';
export { default as LiveAgentDock } from './LiveAgentDock.jsx';
export { default as SubstepPipelineTrack } from './SubstepPipelineTrack.jsx';
export { default as StepReportBar } from './StepReportBar.jsx';
export { default as SuggestionCards } from './SuggestionCards.jsx';
