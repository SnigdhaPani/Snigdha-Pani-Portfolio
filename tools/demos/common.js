// Replaces the server with sample data kept in this browser, so the demo needs no database.
import axios from 'axios'

export function startDemo({ key, roles, seed, routes, home }) {
  const p = key + ':'
  const store = window.demoStore = {
    getItem: k => localStorage.getItem(p + k),
    setItem: (k, v) => { try { localStorage.setItem(p + k, v) } catch { /* storage full: keep going in memory */ } },
    removeItem: k => localStorage.removeItem(p + k),
  }
  let db
  try { db = JSON.parse(store.getItem('db')) } catch { db = null }
  if (!db) { db = seed(); store.setItem('db', JSON.stringify(db)) }

  const fail = (status, data) => { throw { status, data } }
  axios.defaults.adapter = async config => {
    const url = new URL(config.url, 'http://demo.local')
    const path = url.pathname.replace(/^\/api/, '')
    const query = { ...Object.fromEntries(url.searchParams), ...(config.params || {}) }
    const body = typeof config.data === 'string' && config.data ? JSON.parse(config.data) : config.data || {}
    const token = String(config.headers?.Authorization || '').replace('Bearer demo-', '')
    const me = db.users.find(u => String(u.id) === token)
    await new Promise(r => setTimeout(r, 120))
    const reply = (status, data) => ({ status, statusText: '', headers: {}, config, data: JSON.parse(JSON.stringify(data ?? {})) })
    try {
      for (const [method, pattern, fn, open] of routes) {
        const m = method === config.method.toLowerCase() && path.match(pattern)
        if (!m) continue
        if (!open && !me) fail(401, { message: 'Please sign in' })
        const out = fn({ db, me, body, query, id: m[1], id2: m[2], fail })
        store.setItem('db', JSON.stringify(db))
        return reply(200, out)
      }
      fail(404, { message: 'This part is not available in the demo' })
    } catch (e) {
      if (!e.status) throw e
      const err = new axios.AxiosError('Request failed with status ' + e.status, 'ERR_BAD_REQUEST', config, null, reply(e.status, e.data))
      return Promise.reject(err)
    }
  }

  const bar = document.createElement('div')
  bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Demo controls')
  bar.style.cssText = 'position:fixed;left:0;right:0;bottom:0;z-index:9999;display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;padding:8px 12px;background:#1f1f1f;color:#fff;font:14px/1.4 system-ui,sans-serif'
  const add = (tag, text, act) => {
    const el = document.createElement(tag); el.textContent = text
    if (act) { el.style.cssText = 'all:unset;cursor:pointer;background:#fff;color:#1f1f1f;border-radius:99px;padding:6px 14px;font-weight:600'; el.onclick = act; el.onfocus = () => { el.style.outline = '3px solid #fc4a1a' }; el.onblur = () => { el.style.outline = '' } }
    bar.append(el); return el
  }
  add('span', 'Demo with sample data, saved only in this browser.')
  roles.forEach(([label, userId]) => add('button', label, () => {
    const u = db.users.find(x => x.id === userId)
    store.setItem('token', 'demo-' + u.id); store.setItem('role', u.role); store.setItem('user', JSON.stringify(u))
    location.hash = home(u); location.reload()
  }))
  add('button', 'Reset', () => { Object.keys(localStorage).filter(k => k.startsWith(p)).forEach(k => localStorage.removeItem(k)); location.hash = '#/'; location.reload() })
  const back = add('a', 'Back to portfolio'); back.href = '../../projects/' + key + '/'; back.style.cssText = 'color:#fff;padding:6px'
  const css = document.createElement('style')
  document.head.append(css); document.body.append(bar)
  const fit = () => { css.textContent = `body{padding-bottom:${bar.offsetHeight}px}.sticky.bottom-0{bottom:${bar.offsetHeight}px!important}aside.fixed{bottom:${bar.offsetHeight}px!important}` }
  fit(); addEventListener('resize', fit)
}
