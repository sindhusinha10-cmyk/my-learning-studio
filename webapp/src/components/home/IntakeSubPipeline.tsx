'use client';

import { useState } from 'react';
import { Plus, Check, ArrowRight, AlertTriangle, FileText, ChevronRight } from 'lucide-react';
import { cn } from '@/lib/utils';
import type { IntakeSubPipeline as IntakeSubPipelineData } from '@/lib/intake';
import {
  newIntakeItem,
  markScopeChecked,
  markRightsChecked,
  markReviewed,
  routeIntake,
  intakeProgress,
  pendingUserInputCount,
} from '@/lib/intake';
import type { IntakeItem } from '@/lib/pipeline';

interface IntakeSubPipelineProps {
  pipeline: IntakeSubPipelineData;
  onChange: (pipeline: IntakeSubPipelineData) => void;
}

export default function IntakeSubPipeline({
  pipeline,
  onChange,
}: IntakeSubPipelineProps) {
  const [items, setItems] = useState<IntakeItem[]>(pipeline.items);

  const addItem = (title: string, note: string) => {
    const id = `intake-${Date.now()}`;
    const item = newIntakeItem(id, title, note);
    setItems((prev) => [...prev, item]);
    onChange({ ...pipeline, items: [...items, item] });
  };

  const toggleScope = (id: string) => {
    setItems((prev) =>
      prev.map((i) => (i.id === id ? markScopeChecked(i) : i)),
    );
    onChange({ ...pipeline, items: items.map((i) => (i.id === id ? markScopeChecked(i) : i)) });
  };

  const toggleRights = (id: string) => {
    setItems((prev) =>
      prev.map((i) => (i.id === id ? markRightsChecked(i) : i)),
    );
    onChange({ ...pipeline, items: items.map((i) => (i.id === id ? markRightsChecked(i) : i)) });
  };

  const toggleReview = (id: string) => {
    setItems((prev) =>
      prev.map((i) => (i.id === id ? markReviewed(i) : i)),
    );
    onChange({ ...pipeline, items: items.map((i) => (i.id === id ? markReviewed(i) : i)) });
  };

  const routeItem = (id: string) => {
    const item = items.find((i) => i.id === id);
    if (!item) return;
    const routed = routeIntake(item);
    setItems((prev) => prev.map((i) => (i.id === id ? routed : i)));
    onChange({ ...pipeline, items: items.map((i) => (i.id === id ? routed : i)) });
  };

  const progress = intakeProgress(items);
  const pending = pendingUserInputCount(items);

  return (
    <section className="card p-6 space-y-5 animate-fade-in">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h3 className="font-bold text-ink-900 text-lg">Home Intake Sub-Pipeline</h3>
          <p className="text-xs text-ink-500 mt-1">
            Capture a note/file, check scope and rights, suggest a destination, route only reviewed work.
          </p>
        </div>
        <div
          className={cn(
            'px-3 py-1 rounded-full text-xs font-semibold border',
            progress === 100 && items.length > 0
              ? 'bg-sage/10 text-sage-800 border-sage/30'
              : 'bg-blue/10 text-blue-800 border-blue/30',
          )}
        >
          {progress}% routed ({items.length - pending} of {items.length})
        </div>
      </div>

      <div className="space-y-3">
        {items.length === 0 ? (
          <div className="p-4 rounded-lg bg-parchment-50 border border-parchment-200 text-center text-xs text-ink-500">
            No intake items yet. Add a note or file below to begin.
          </div>
        ) : (
          items.map((item) => (
            <div
              key={item.id}
              className={cn(
                'p-3.5 rounded-lg border flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3',
                item.routed ? 'bg-sage/50 border-sage/20' : 'bg-white border-parchment-200',
              )}
            >
              <div className="flex-1 min-w-0 space-y-1">
                <div className="flex items-center gap-2">
                  <span className="font-medium text-ink-800 truncate">{item.title}</span>
                  {item.fileRef && (
                    <span className="text-[10px] font-mono text-ink-400 bg-parchment-100 px-1.5 py-0.5 rounded">
                      {item.fileRef}
                    </span>
                  )}
                </div>
                <p className="text-[11px] text-ink-500 line-clamp-2">{item.note}</p>
                <div className="flex items-center gap-3 text-[10px]">
                  <span className="text-ink-500">destination:</span>
                  <span className="font-mono text-ink-700 truncate">
                    {item.suggestedDestination || '(none)'}
                  </span>
                </div>
              </div>
              <div className="flex items-center gap-2">
                <button
                  onClick={() => toggleScope(item.id)}
                  disabled={item.routed}
                  className={cn(
                    'p-1.5 rounded hover:bg-parchment-100 transition-colors disabled:opacity-50',
                    item.scopeChecked ? 'text-sage-600' : 'text-ink-400',
                  )}
                  title="Scope checked"
                >
                  <Check className={cn('w-4 h-4', item.scopeChecked ? 'fill-sage-600' : '')} />
                </button>
                <button
                  onClick={() => toggleRights(item.id)}
                  disabled={item.routed}
                  className={cn(
                    'p-1.5 rounded hover:bg-parchment-100 transition-colors disabled:opacity-50',
                    item.rightsChecked ? 'text-sage-600' : 'text-ink-400',
                  )}
                  title="Rights checked"
                >
                  <FileText className={cn('w-4 h-4', item.rightsChecked ? 'fill-sage-600' : '')} />
                </button>
                <button
                  onClick={() => toggleReview(item.id)}
                  disabled={item.routed}
                  className={cn(
                    'p-1.5 rounded hover:bg-parchment-100 transition-colors disabled:opacity-50',
                    item.reviewed ? 'text-sage-600' : 'text-ink-400',
                  )}
                  title="Reviewed"
                >
                  <AlertTriangle className={cn('w-4 h-4', item.reviewed ? 'fill-sage-600' : '')} />
                </button>
                <button
                  onClick={() => routeItem(item.id)}
                  disabled={!item.scopeChecked || !item.rightsChecked || !item.reviewed}
                  className={cn(
                    'px-2.5 py-1 rounded text-xs font-semibold transition-colors disabled:opacity-50 disabled:cursor-not-allowed',
                    item.routed
                      ? 'bg-sage text-sage-100'
                      : !item.scopeChecked || !item.rightsChecked || !item.reviewed
                        ? 'bg-parchment-200 text-ink-500'
                        : 'bg-blue text-blue-100',
                  )}
                >
                  <ArrowRight className="w-3 h-3" />
                </button>
                <span
                  className={cn(
                    'text-[10px] font-semibold',
                    item.routed ? 'text-sage-700' : 'text-ink-400',
                  )}
                >
                  {item.routed ? 'routed' : 'pending'}
                </span>
              </div>
            </div>
          ))
        )}
      </div>

      {pending > 0 && (
        <div className="p-3 rounded-lg bg-amber/50 border border-amber-100 text-xs text-amber-800 flex items-center gap-2">
          <AlertTriangle className="w-4 h-4" />
          {pending} item{pending === 1 ? '' : 's'} awaiting your review or routing decision.
        </div>
      )}

      <div className="pt-4 border-t border-parchment-200">
        <div className="flex items-center gap-2 mb-3">
          <Plus className="w-4 h-4 text-blue-600" />
          <label className="text-sm font-medium text-ink-700">Add intake item</label>
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <input
            id="intake-title"
            placeholder="Title (e.g. Preamble wording decision)"
            className="input py-2 text-sm"
          />
          <input
            id="intake-note"
            placeholder="Note / scope question"
            className="input py-2 text-sm"
          />
          <button
            onClick={() => {
              const titleEl = document.getElementById('intake-title') as HTMLInputElement | null;
              const noteEl = document.getElementById('intake-note') as HTMLInputElement | null;
              const title = titleEl?.value.trim();
              const note = noteEl?.value.trim();
              if (!title || !note) return;
              addItem(title, note);
              if (titleEl) titleEl.value = '';
              if (noteEl) noteEl.value = '';
            }}
            className="btn-primary text-sm px-4 py-2"
          >
            <ChevronRight className="w-3.5 h-3.5 mr-1" /> Add
          </button>
        </div>
      </div>
    </section>
  );
}
