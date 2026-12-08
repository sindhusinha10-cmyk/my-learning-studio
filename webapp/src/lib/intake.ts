import { IntakeItem, StepStatus } from '@/lib/pipeline';

export interface IntakeSubPipeline {
  id: string;
  title: string;
  items: IntakeItem[];
}

export function newIntakeItem(
  id: string,
  title: string,
  note: string,
  options: { fileRef?: string; suggestedDestination?: string } = {},
): IntakeItem {
  return {
    id,
    title,
    note,
    fileRef: options.fileRef,
    scopeChecked: false,
    rightsChecked: false,
    suggestedDestination: options.suggestedDestination ?? '',
    routed: false,
    reviewed: false,
    status: 'pending',
  };
}

export function markScopeChecked(item: IntakeItem): IntakeItem {
  return { ...item, scopeChecked: true };
}

export function markRightsChecked(item: IntakeItem): IntakeItem {
  return { ...item, rightsChecked: true };
}

export function markReviewed(item: IntakeItem): IntakeItem {
  return { ...item, reviewed: true };
}

export function markRouted(item: IntakeItem): IntakeItem {
  return { ...item, routed: true, status: 'done' as StepStatus };
}

export function routeIntake(item: IntakeItem): IntakeItem {
  const ready = item.scopeChecked && item.rightsChecked && item.reviewed;
  if (!ready) return item;
  return markRouted(item);
}

export function intakeProgress(items: IntakeItem[]): number {
  if (items.length === 0) return 0;
  const done = items.filter((i) => i.routed).length;
  return Math.round((done / items.length) * 100);
}

export function pendingUserInputCount(items: IntakeItem[]): number {
  return items.filter((i) => !i.reviewed || !i.routed).length;
}
