import { appConfig } from './metadata';

const stats = [
  { label: "Today's Sales", value: '₹4,82,000' },
  { label: 'Monthly Sales', value: '₹24,10,000' },
  { label: "Today's Profit", value: '₹1,12,500' },
  { label: 'Gold Stock', value: '128.4g' },
  { label: 'Silver Stock', value: '560.2g' },
  { label: 'Cash', value: '₹3,20,000' }
];

const modules = ['Customers', 'Suppliers', 'Inventory', 'Sales', 'Reports', 'Accounting'];

export default function HomePage() {
  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top,_#111827,_#030712)] p-4 text-slate-100 sm:p-6">
      <div className="mx-auto flex max-w-7xl flex-col gap-6">
        <header className="flex flex-wrap items-center justify-between rounded-[28px] border border-white/10 bg-white/10 p-6 backdrop-blur-xl">
          <div>
            <p className="text-sm uppercase tracking-[0.35em] text-slate-400">{appConfig.title}</p>
            <h1 className="mt-2 text-3xl font-semibold">{appConfig.subtitle}</h1>
          </div>
          <div className="rounded-2xl border border-amber-400/30 bg-amber-400/10 px-4 py-3 text-sm text-amber-200">
            Owner • Online • 24/7
          </div>
        </header>

        <section className="grid gap-4 md:grid-cols-3">
          {stats.map((item) => (
            <article key={item.label} className="rounded-[24px] border border-white/10 bg-slate-950/70 p-5 shadow-2xl shadow-black/20">
              <p className="text-sm text-slate-400">{item.label}</p>
              <p className="mt-3 text-2xl font-semibold">{item.value}</p>
            </article>
          ))}
        </section>

        <section className="grid gap-6 lg:grid-cols-[1.6fr_1fr]">
          <article className="rounded-[28px] border border-white/10 bg-slate-950/70 p-6">
            <div className="flex items-center justify-between">
              <h2 className="text-xl font-semibold">Sales overview</h2>
              <span className="text-sm text-slate-400">Daily • Monthly • Profit</span>
            </div>
            <div className="mt-6 h-56 rounded-[24px] border border-dashed border-white/10 bg-gradient-to-br from-amber-500/10 via-transparent to-slate-900 p-6">
              <p className="text-sm text-slate-400">Charts and analytics are ready to be connected to the backend reporting layer.</p>
            </div>
          </article>

          <article className="rounded-[28px] border border-white/10 bg-slate-950/70 p-6">
            <h2 className="text-xl font-semibold">Core modules</h2>
            <div className="mt-4 grid gap-3 sm:grid-cols-2">
              {modules.map((module) => (
                <div key={module} className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm text-slate-300">
                  {module}
                </div>
              ))}
            </div>
          </article>
        </section>
      </div>
    </main>
  );
}
