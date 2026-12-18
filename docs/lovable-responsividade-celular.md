# Correção de responsividade no celular — APLICADA no Lovable (commit 236043a) e publicada em 18/12/2026

Testada numa cópia local em 360, 412 e 1280 px. Antes e depois: https://claude.ai/artifact/168y3NXjuMqPuVG5gwrgfA
Envie o texto abaixo, a partir de "Correção de responsividade", como uma única mensagem ao Lovable.

Correção de responsividade no celular. Aplique EXATAMENTE as substituições abaixo (somente classes/markup; nenhuma lógica muda). Cada bloco: arquivo, texto ATUAL (deve existir exatamente o número de vezes indicado) e texto NOVO. Já testei localmente em 360px, 412px e 1280px: nenhuma página fica mais larga que a tela e o desktop não muda. Não faça outras alterações. Depois rode os testes existentes e o build.

### src/components/app-shell.tsx
1.
ATUAL:
```
label: "Dashboard", icon
```
NOVO:
```
label: "Dashboard", short: "Início", icon
```
2.
ATUAL:
```
label: "Cronograma", icon
```
NOVO:
```
label: "Cronograma", short: "Plano", icon
```
3.
ATUAL:
```
label: "Estudar", icon
```
NOVO:
```
label: "Estudar", short: "Estudar", icon
```
4.
ATUAL:
```
label: "Simulados", icon
```
NOVO:
```
label: "Simulados", short: "Simulado", icon
```
5.
ATUAL:
```
label: "Provas anteriores", icon
```
NOVO:
```
label: "Provas anteriores", short: "Provas", icon
```
6.
ATUAL:
```
label: "Desempenho", icon
```
NOVO:
```
label: "Desempenho", short: "Notas", icon
```
7.
ATUAL:
```
label: "Perfil", icon
```
NOVO:
```
label: "Perfil", short: "Perfil", icon
```
8.
ATUAL:
```
<nav className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-7 border-t bg-card/95 px-1 pb-[env(safe-area-inset-bottom)] backdrop-blur-md md:hidden"
```
NOVO:
```
<nav className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-7 border-t bg-card/95 pb-[env(safe-area-inset-bottom)] backdrop-blur-md md:hidden"
```
9.
ATUAL:
```
className={`flex min-w-0 flex-col items-center gap-1 py-2.5 text-[9px] font-semibold ${active ? "text-primary" : "text-muted-foreground"}`}><item.icon className="size-[18px]" /><span className="truncate">{item.label}</span></Link>
```
NOVO:
```
aria-label={item.label} className={`flex min-w-0 flex-col items-center gap-1 px-0.5 py-2 text-[10px] font-semibold leading-tight tracking-tight ${active ? "text-primary" : "text-muted-foreground"}`}><item.icon className="size-5 shrink-0" /><span className="w-full truncate text-center">{item.short}</span></Link>
```

### src/components/common.tsx
10.
ATUAL:
```
<div className="mb-8 grid grid-cols-[minmax(0,1fr)_auto] items-end gap-4">
```
NOVO:
```
<div className="mb-6 flex flex-col gap-4 sm:mb-8 sm:grid sm:grid-cols-[minmax(0,1fr)_auto] sm:items-end">
```
11.
ATUAL:
```
{action && <div className="shrink-0">{action}</div>}
```
NOVO:
```
{action && <div className="min-w-0 sm:shrink-0">{action}</div>}
```

### src/routes/estudar.index.tsx
12.
ATUAL:
```
<div className="grid gap-2 sm:grid-cols-3"><select
```
NOVO:
```
<div className="grid grid-cols-1 gap-2 sm:grid-cols-3"><select
```
13. (substituir as 3 ocorrências)
ATUAL:
```
className="h-10 rounded-lg border bg-background px-3 text-xs"
```
NOVO:
```
className="h-10 w-full min-w-0 rounded-lg border bg-background px-3 text-xs"
```
14.
ATUAL:
```
<div className="mb-4 flex items-center gap-2 text-xs text-muted-foreground">
```
NOVO:
```
<div className="mb-4 flex flex-wrap items-center gap-x-2 gap-y-2 text-xs text-muted-foreground">
```

### src/routes/index.tsx
15.
ATUAL:
```
className="shrink-0 text-muted-foreground opacity-0 transition group-hover:opacity-100"
```
NOVO:
```
className="shrink-0 p-1 text-primary transition md:text-muted-foreground md:opacity-0 md:group-hover:opacity-100"
```
16.
ATUAL:
```
width={48} tick={{ fill: "var(--muted-foreground)", fontSize: 11 }}
```
NOVO:
```
width={88} tick={{ fill: "var(--muted-foreground)", fontSize: 10 }}
```
17.
ATUAL:
```
<div className="mt-5 grid gap-5 lg:grid-cols-[1.35fr_1fr]">
```
NOVO:
```
<div className="mt-5 grid gap-5 lg:grid-cols-[1.35fr_1fr] [&>*]:min-w-0">
```
18.
ATUAL:
```
<div className="mt-5 grid gap-5 lg:grid-cols-2"><section
```
NOVO:
```
<div className="mt-5 grid gap-5 lg:grid-cols-2 [&>*]:min-w-0"><section
```

### src/components/exam-report.tsx
19.
ATUAL:
```
<div className="mt-5 grid gap-5 lg:grid-cols-2"><section
```
NOVO:
```
<div className="mt-5 grid gap-5 lg:grid-cols-2 [&>*]:min-w-0"><section
```
20.
ATUAL:
```
<div key={row.subject.id} className="flex items-center justify-between text-xs"><span>{row.subject.name}</span><span className="font-mono text-muted-foreground">
```
NOVO:
```
<div key={row.subject.id} className="flex items-center justify-between gap-3 text-xs"><span className="min-w-0">{row.subject.name}</span><span className="shrink-0 font-mono text-muted-foreground">
```
21.
ATUAL:
```
<XAxis dataKey="subject.short_name" tick={{ fill: "var(--muted-foreground)", fontSize: 11 }}
```
NOVO:
```
<XAxis dataKey="subject.short_name" tick={{ fill: "var(--muted-foreground)", fontSize: 10 }}
```
22.
ATUAL:
```
<div className="overflow-x-auto"><table className="w-full min-w-[520px] text-left text-sm">
```
NOVO:
```
<div className="divide-y sm:hidden">{byTopic.map((row) => <Link key={row.topic.id} to="/estudar/$topicId" params={{ topicId: row.topic.id }} className="flex items-center gap-3 p-4"><div className="min-w-0 flex-1"><p className="text-sm font-semibold leading-5">{row.topic.name}</p><p className={`mt-1 font-mono text-[11px] ${row.accuracy < 60 ? "text-destructive" : "text-lime-foreground"}`}>{row.correct}/{row.total} · {row.accuracy.toFixed(0)}%</p></div><ArrowRight className="size-4 shrink-0 text-primary" /></Link>)}</div><div className="hidden overflow-x-auto sm:block"><table className="w-full min-w-[520px] text-left text-sm">
```
23.
ATUAL:
```
<p className="truncate text-sm font-semibold">{row.topic.name}</p>
```
NOVO:
```
<p className="text-sm font-semibold leading-5">{row.topic.name}</p>
```

### src/routes/desempenho.tsx
24.
ATUAL:
```
{attempts.length ? <div className="overflow-x-auto"><table className="w-full min-w-[650px] text-left text-sm">
```
NOVO:
```
{attempts.length ? <><div className="divide-y sm:hidden">{attempts.map((attempt) => <Link key={attempt.id} to="/simulados/$attemptId" params={{ attemptId: attempt.id }} className="flex items-center gap-3 p-4"><div className="min-w-0 flex-1"><div className="flex flex-wrap items-center gap-2"><Badge tone={attempt.mode === "oficial" ? "purple" : "default"}>{modeLabels[attempt.mode]}</Badge><span className="text-xs text-muted-foreground">{formatDate(attempt.started_at, "dd/MM/yyyy")}</span></div><p className="mt-2 font-mono text-[11px] text-muted-foreground">{attempt.correct}/{attempt.total} acertos · CB {score(attempt.basic_score)} · CE {score(attempt.specific_score)}</p></div><div className="shrink-0 text-right"><p className={`font-mono text-lg font-bold ${(attempt.weighted_score ?? 0) >= 5 ? "text-lime-foreground" : ""}`}>{score(attempt.weighted_score)}</p><p className="text-[10px] font-bold text-primary">Relatório</p></div></Link>)}</div><div className="hidden overflow-x-auto sm:block"><table className="w-full min-w-[650px] text-left text-sm">
```
25.
ATUAL:
```
</tr>)}</tbody></table></div> : <div className="p-8
```
NOVO:
```
</tr>)}</tbody></table></div></> : <div className="p-8
```
26.
ATUAL:
```
<div className="mb-5 flex items-center gap-3"><div className="rounded-lg bg-destructive/10
```
NOVO:
```
<div className="mb-5 flex items-center gap-3"><div className="shrink-0 rounded-lg bg-destructive/10
```
27.
ATUAL:
```
<div><h2 className="text-xl font-extrabold">Caderno de Erros</h2>
```
NOVO:
```
<div className="min-w-0 flex-1"><h2 className="text-xl font-extrabold">Caderno de Erros</h2>
```
28.
ATUAL:
```
<Link to="/simulados" className="inline-flex h-10 items-center gap-2 rounded-lg bg-primary px-4
```
NOVO:
```
<Link to="/simulados" className="inline-flex h-10 w-full items-center justify-center gap-2 rounded-lg bg-primary px-4 sm:w-auto
```

### src/routes/cronograma.tsx
29.
ATUAL:
```
<p className="mt-1 text-xs capitalize text-muted-foreground">{task.kind.replace("_", " ")} · {task.minutes} min</p>
```
NOVO:
```
<p className="mt-1 text-xs text-muted-foreground"><span className="capitalize">{task.kind.replace("_", " ")}</span> · {task.minutes} min</p>
```
30.
ATUAL:
```
disabled={recalculating} className={primaryButtonClass}><RefreshCw className={`size-4 ${recalculating ? "animate-spin" : ""}`} /><span className="hidden sm:inline">{recalculating ? "Recalculando…" : "Recalcular plano"}</span>
```
NOVO:
```
disabled={recalculating} className={`${primaryButtonClass} w-full sm:w-auto`}><RefreshCw className={`size-4 ${recalculating ? "animate-spin" : ""}`} /><span>{recalculating ? "Recalculando…" : "Recalcular plano"}</span>
```
31.
ATUAL:
```
<select value={subjectFilter} onChange={(event) => setSubjectFilter(event.target.value)} className="h-10 rounded-lg border bg-card px-3 text-sm"
```
NOVO:
```
<select value={subjectFilter} onChange={(event) => setSubjectFilter(event.target.value)} className="h-10 w-full min-w-0 rounded-lg border bg-card px-3 text-sm sm:w-auto"
```

### src/routes/estudar.$topicId.tsx
32.
ATUAL:
```
className="h-10 rounded-lg border bg-card px-3 text-xs font-semibold" aria-label="Status do tópico"
```
NOVO:
```
className="h-10 w-full rounded-lg border bg-card px-3 text-xs font-semibold sm:w-auto" aria-label="Status do tópico"
```
33.
ATUAL:
```
<div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_340px]"><div className="space-y-5">
```
NOVO:
```
<div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_340px]"><div className="min-w-0 space-y-5">
```

### src/routes/perfil.tsx
34.
ATUAL:
```
<button onClick={() => void save()} disabled={saving} className={primaryButtonClass}>
```
NOVO:
```
<button onClick={() => void save()} disabled={saving} className={`${primaryButtonClass} w-full sm:w-auto`}>
```
35.
ATUAL:
```
<div className="grid gap-5 lg:grid-cols-[1fr_340px]"><div className="space-y-5">
```
NOVO:
```
<div className="grid gap-5 lg:grid-cols-[minmax(0,1fr)_340px]"><div className="min-w-0 space-y-5">
```

### src/routes/simulados.index.tsx
36.
ATUAL:
```
<div className="mt-6 flex justify-end"><button onClick={start} className={primaryButtonClass}>
```
NOVO:
```
<div className="mt-6 flex justify-end"><button onClick={start} className={`${primaryButtonClass} w-full sm:w-auto`}>
```
37.
ATUAL:
```
<div className="mt-5 grid gap-5 lg:grid-cols-[minmax(0,1fr)_240px]"><main className="surface p-5 sm:p-7">
```
NOVO:
```
<div className="mt-5 grid gap-5 lg:grid-cols-[minmax(0,1fr)_240px]"><main className="surface min-w-0 p-4 sm:p-7">
```
38.
ATUAL:
```
<label key={topic.id} className="flex items-center gap-2 rounded-lg border p-2.5 text-xs"><input type="checkbox" checked={selectedTopics.includes(topic.id)} onChange={() => toggleList(topic.id, selectedTopics, setSelectedTopics)} className="accent-[var(--primary)]" /><span className="truncate">
```
NOVO:
```
<label key={topic.id} className="flex items-start gap-2 rounded-lg border p-2.5 text-xs leading-5"><input type="checkbox" checked={selectedTopics.includes(topic.id)} onChange={() => toggleList(topic.id, selectedTopics, setSelectedTopics)} className="mt-1 shrink-0 accent-[var(--primary)]" /><span className="min-w-0">
```
39.
ATUAL:
```
<div className="mt-3 grid gap-2 sm:grid-cols-2">{subjects.map
```
NOVO:
```
<div className="mt-3 grid grid-cols-2 gap-2">{subjects.map
```

### src/components/question-text.tsx
40.
ATUAL:
```
return <span className={`whitespace-pre-line ${className ?? ""}`}>
```
NOVO:
```
return <span className={`whitespace-pre-line [overflow-wrap:anywhere] ${className ?? ""}`}>
```
41.
ATUAL:
```
return <div className={`min-w-0 max-w-full space-y-3 ${className ?? ""}`}>
```
NOVO:
```
return <div className={`min-w-0 max-w-full space-y-3 [overflow-wrap:anywhere] ${className ?? ""}`}>
```
