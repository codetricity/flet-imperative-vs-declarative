| Dimension                | Flet `ft.use_state`                        | React `useState`                              |
| ------------------------ | ------------------------------------------ | --------------------------------------------- |
| Primary purpose          | Local component state                      | Local component state                         |
| Where it runs            | Python (typically server-side)             | Browser / client runtime                      |
| Basic API shape          | `value, set_value = ft.use_state(initial)` | `const [value, setValue] = useState(initial)` |
| Component type           | `@ft.component` (function component)       | Function component                            |
| Render trigger           | `set_value(...)` schedules a re-render     | `setValue(...)` schedules a re-render         |
| Who reconciles UI        | Flet renderer (diff + sync to client)      | React reconciler (virtual DOM diff)           |
| UI mutation              | Not allowed in declarative mode            | Not allowed                                   |
| State ownership          | Framework-owned                            | Framework-owned                               |
| Requires render context  | **Yes** (`page.render(App)`)               | Always present (handled by React)             |
| Hook call rules          | Must run inside component render context   | Must run at top level of component            |
| Update granularity       | Component re-render (server → client diff) | Component re-render (local DOM diff)          |
| Performance boundary     | Network + Python execution                 | Local CPU / GPU                               |
| Immutability expectation | Recommended (Python values)                | Strongly encouraged (JS objects)              |
| Functional updater form  | Not clearly documented / version-dependent | Fully supported (`set(v => …)`)               |
| Typical failure mode     | “No current renderer” if mis-mounted       | Hook order violations                         |
| Mental model             | React hooks on the **server**              | Declarative UI on the **client**              |
