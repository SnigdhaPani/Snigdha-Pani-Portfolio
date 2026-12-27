import { startDemo } from './demo-common.js'

const ago = d => new Date(Date.now() - d * 864e5).toISOString().slice(0, 10)
const inr = v => v ? '₹' + Number(v).toLocaleString('en-IN') : '--'
const brand = (id, name, companyName, email, extra) => ({ id, name, companyName, email, role: 'brand', ...extra })
const creator = (id, name, handle, niche, followerCount, engagementRate, location, bio, platforms = ['Instagram']) => ({ id, name, handle, niche, followerCount, engagementRate, location, bio, platforms, email: handle + '@example.com', role: 'influencer', postsPerMonth: '12', avgReach: '18K', baseRate: '15000', website: '', portfolio: [] })
const acc = u => ({ user: u, token: 'demo-' + u.id, role: u.role })
const stats = u => ({ Followers: u.followerCount || '--', EngagementRate: u.engagementRate || '--', PostsMonth: u.postsPerMonth || '--', AvgReach: u.avgReach || '--' })
const find = (db, id) => db.users.find(u => u.id === Number(id))
const newId = db => ++db.seq
const notify = (db, to, type, text, link) => db.notifications.unshift({ id: newId(db), to, type, text, link, time: 'Just now', read: false })
const latest = (db, b, c) => { const s = db.requests.filter(r => r.brandId === b && r.creatorId === c).map(r => r.status); return ['accepted', 'pending', 'rejected'].find(x => s.includes(x)) || null }
const toCreator = (db, me, u) => ({ ...u, userId: u.id, followers: u.followerCount, stats: stats(u), requestStatus: me?.role === 'brand' ? latest(db, me.id, u.id) : null })
const toProfile = u => ({ ...u, stats: stats(u), completeness: Math.round(100 * ['handle', 'bio', 'location', 'niche', 'baseRate', 'website', 'followerCount', 'avatar'].filter(k => u[k]).length / 8) })
const toCampaign = (db, me, c) => {
  const b = find(db, c.brandId), rs = db.requests.filter(r => r.campaignId === c.id), app = rs.find(r => r.creatorId === me?.id && r.by === 'INFLUENCER')
  return { ...c, brandName: b?.companyName, verified: true, category: c.industry, budget: inr(c.budgetMax), deadline: c.draftDeadline || '--', requestCount: rs.length, acceptedCount: rs.filter(r => r.status === 'accepted').length, brandCampaignCount: db.campaigns.filter(x => x.brandId === c.brandId).length, hasApplied: !!app, applicationStatus: app?.status || null }
}
const toRequest = (db, r) => { const c = db.campaigns.find(x => x.id === r.campaignId); return { ...r, campaignTitle: c?.title, category: c?.industry, brandName: find(db, r.brandId)?.companyName, creatorName: find(db, r.creatorId)?.name, creatorProfileId: r.creatorId } }
const own = ({ db, me, id, fail }) => db.campaigns.find(c => c.id === Number(id) && c.brandId === me.id) || fail(404, 'Campaign not found')
const chat = ({ db, me, id, fail }) => db.conversations.find(c => c.id === Number(id) && c.users.includes(me.id)) || fail(404, 'Conversation not found')
const list = (k, a) => ({ [k]: a, total: a.length })
const register = role => ({ db, body, fail }) => {
  if (db.users.some(u => u.email === body.email)) fail(409, { message: 'Email already registered' })
  const { password, confirmPassword, ...rest } = body
  const u = { ...rest, id: newId(db), role, portfolio: [], platforms: body.platforms || [body.primaryPlatform, ...(body.otherPlatforms || [])].filter(Boolean) }
  db.users.push(u); return acc(u)
}

startDemo({
  key: 'influencehub',
  roles: [['View as brand', 1], ['View as creator', 10]],
  home: u => u.role === 'brand' ? '#/brand/discover' : '#/influencer/campaigns',
  seed: () => ({
    seq: 1000,
    users: [
      brand(1, 'Brand Manager', 'Sample Skincare Co', 'brand@example.com', { industry: 'Beauty & Skincare', location: 'Hyderabad', description: 'A made-up skincare brand used for this demo.', contentTypes: ['UGC Video', 'Instagram Post'], platforms: ['Instagram', 'YouTube'] }),
      brand(2, 'Marketing Lead', 'Sample Fitness Studio', 'fitness@example.com', { industry: 'Health & Fitness', location: 'Pune', description: 'A made-up fitness brand used for this demo.', contentTypes: ['UGC Video'], platforms: ['YouTube'] }),
      creator(10, 'Isha Sample', 'isha.creates', 'Beauty', '48K', '4.8%', 'Hyderabad', 'Simple skincare routines and honest product reviews.', ['Instagram', 'YouTube']),
      creator(11, 'Dev Sample', 'dev.moves', 'Fitness', '92K', '3.9%', 'Pune', 'Home workouts for people with busy weeks.', ['YouTube', 'Instagram']),
      creator(12, 'Tara Sample', 'tara.eats', 'Food', '31K', '6.1%', 'Chennai', 'Weeknight recipes and street food trails.'),
      creator(13, 'Neel Sample', 'neel.unboxed', 'Technology', '120K', '2.7%', 'Bangalore', 'Phones, gadgets and apps explained in plain language.', ['YouTube']),
      creator(14, 'Zoya Sample', 'zoya.glow', 'Beauty', '22K', '7.2%', 'Mumbai', 'Everyday makeup under 10 minutes.'),
      creator(15, 'Kiran Sample', 'kiran.wanders', 'Travel', '67K', '4.3%', 'Delhi', 'Budget weekend trips across India.'),
    ],
    campaigns: [
      { id: 101, brandId: 1, title: 'Summer Sunscreen Launch', productName: 'Daily Sunscreen', industry: 'Beauty & Skincare', description: 'Show how our lightweight sunscreen fits into your morning routine.', contentTypes: ['UGC Video', 'Instagram Post'], platforms: ['Instagram'], creatorCount: 5, deliverables: '2 Reels and 3 Stories with a brand mention', budgetMin: 10000, budgetMax: 60000, draftDeadline: ago(-30), status: 'active', postedDate: ago(4), visibility: 'Public' },
      { id: 102, brandId: 1, title: 'Night Routine Series', productName: 'Repair Serum', industry: 'Beauty & Skincare', description: 'A four-week series on building a simple night routine.', contentTypes: ['UGC Video'], platforms: ['YouTube'], creatorCount: 2, deliverables: '4 short videos', budgetMin: 20000, budgetMax: 80000, draftDeadline: ago(-45), status: 'paused', postedDate: ago(12), visibility: 'Public' },
      { id: 103, brandId: 2, title: '30-Day Home Workout', productName: 'Studio App', industry: 'Health & Fitness', description: 'Take on our 30-day plan and share your honest progress.', contentTypes: ['UGC Video'], platforms: ['YouTube', 'Instagram'], creatorCount: 3, deliverables: '1 long video and 4 Reels', budgetMin: 15000, budgetMax: 50000, draftDeadline: ago(-21), status: 'active', postedDate: ago(2), visibility: 'Public' },
    ],
    requests: [
      { id: 201, by: 'INFLUENCER', brandId: 1, creatorId: 14, campaignId: 101, status: 'pending', date: ago(1), message: 'I post daily sunscreen reminders and would love to try this.', proposedRate: '18000' },
      { id: 202, by: 'INFLUENCER', brandId: 1, creatorId: 10, campaignId: 101, status: 'accepted', date: ago(3), message: 'My audience asks about sunscreen every summer.', proposedRate: '22000' },
      { id: 203, by: 'BRAND', brandId: 2, creatorId: 10, campaignId: 103, status: 'pending', date: ago(1), message: 'Would you like to join our home workout challenge?' },
    ],
    conversations: [{ id: 301, users: [1, 10], messages: [{ id: 1, from: 1, text: 'Hi Isha, we loved your application!', time: new Date(Date.now() - 9e6) }, { id: 2, from: 10, text: 'Thank you! I can share a first draft next week.', time: new Date(Date.now() - 8e6) }] }],
    notifications: [
      { id: 401, to: 1, type: 'request', text: 'Zoya Sample applied to your campaign: Summer Sunscreen Launch', link: '/brand/requests', time: '1 day ago', read: false },
      { id: 402, to: 10, type: 'request', text: 'Sample Fitness Studio sent you a collaboration request', link: '/influencer/requests', time: '1 day ago', read: false },
      { id: 403, to: 10, type: 'campaign', text: 'New campaign posted: 30-Day Home Workout', link: '/influencer/campaigns/103', time: '2 days ago', read: true },
    ],
  }),
  routes: [
    ['post', /^\/auth\/login$/, ({ db, body, fail }) => acc(db.users.find(u => u.email === body.email) || fail(404, { message: 'User not found' })), true],
    ['post', /^\/auth\/register\/brand$/, register('brand'), true],
    ['post', /^\/auth\/register\/influencer$/, register('influencer'), true],
    ['get', /^\/creators$/, ({ db, me }) => list('creators', db.users.filter(u => u.role === 'influencer').map(u => toCreator(db, me, u)))],
    ['get', /^\/creators\/(\d+)$/, ({ db, me, id, fail }) => toCreator(db, me, find(db, id) || fail(404, 'Creator not found'))],
    ['get', /^\/creators\/(\d+)\/similar$/, ({ db, me, id }) => db.users.filter(u => u.role === 'influencer' && u.id !== Number(id) && u.niche === find(db, id)?.niche).map(u => toCreator(db, me, u))],
    ['get', /^\/campaigns$/, ({ db, me, query }) => {
      const a = db.campaigns.filter(c => c.status === 'active' && (!query.brandId || c.brandId === Number(query.brandId)))
      const by = { budget_desc: (x, y) => y.budgetMax - x.budgetMax, budget_asc: (x, y) => x.budgetMax - y.budgetMax, newest: (x, y) => y.postedDate.localeCompare(x.postedDate), deadline: (x, y) => (x.draftDeadline || '').localeCompare(y.draftDeadline || '') }[query.sort]
      return list('campaigns', (by ? a.sort(by) : a).map(c => toCampaign(db, me, c)))
    }],
    ['post', /^\/campaigns$/, ({ db, me, body }) => {
      const c = { ...body, id: newId(db), brandId: me.id, status: body.status || 'active', postedDate: ago(0) }; db.campaigns.unshift(c)
      if (c.status === 'active') db.users.filter(u => u.role === 'influencer').forEach(u => notify(db, u.id, 'campaign', 'New campaign posted: ' + c.title, '/influencer/campaigns/' + c.id))
      return c
    }],
    ['get', /^\/campaigns\/(\d+)$/, ({ db, me, id, fail }) => toCampaign(db, me, db.campaigns.find(c => c.id === Number(id)) || fail(404, 'Campaign not found'))],
    ['put', /^\/campaigns\/(\d+)\/status$/, c => Object.assign(own(c), { status: c.body.status })],
    ['put', /^\/campaigns\/(\d+)$/, c => { const x = own(c); return Object.assign(x, c.body, { id: x.id, brandId: x.brandId }) }],
    ['delete', /^\/campaigns\/(\d+)$/, c => { const x = own(c); c.db.campaigns = c.db.campaigns.filter(y => y !== x) }],
    ['post', /^\/campaigns\/(\d+)\/duplicate$/, c => { const x = { ...own(c), id: newId(c.db), status: 'draft', postedDate: ago(0) }; x.title += ' (copy)'; c.db.campaigns.unshift(x); return x }],
    ['get', /^\/brand\/campaigns$/, ({ db, me, query }) => list('campaigns', db.campaigns.filter(c => c.brandId === me.id && (!query.status || c.status === query.status)).map(c => toCampaign(db, me, c)))],
    ['get', /^\/brand\/profile$/, ({ db, me }) => ({ ...me, completeness: 80, joinDate: '2026', stats: { CampaignsPosted: db.campaigns.filter(c => c.brandId === me.id).length, ActiveCollabs: db.requests.filter(r => r.brandId === me.id && r.status === 'accepted').length } })],
    ['get', /^\/brand\/requests$/, ({ db, me }) => list('requests', db.requests.filter(r => r.brandId === me.id && r.by === 'INFLUENCER').map(r => toRequest(db, r)))],
    ['get', /^\/influencer\/requests$/, ({ db, me }) => list('requests', db.requests.filter(r => r.creatorId === me.id && r.by === 'BRAND').map(r => toRequest(db, r)))],
    ['get', /^\/influencer\/applications$/, ({ db, me }) => db.requests.filter(r => r.creatorId === me.id && r.by === 'INFLUENCER').map(r => toRequest(db, r))],
    ['post', /^\/requests$/, ({ db, me, body, fail }) => {
      const r = { id: newId(db), status: 'pending', date: ago(0) }
      if (me.role === 'influencer') {
        const c = db.campaigns.find(x => x.id === Number(body.campaignId)) || fail(400, 'Invalid campaignId')
        if (db.requests.some(x => x.creatorId === me.id && x.campaignId === c.id && x.by === 'INFLUENCER' && x.status === 'pending')) fail(400, 'You have already applied for this campaign.')
        Object.assign(r, { by: 'INFLUENCER', brandId: c.brandId, creatorId: me.id, campaignId: c.id, message: body.message, proposedRate: body.proposedRate })
        notify(db, c.brandId, 'request', me.name + ' applied to your campaign: ' + c.title, '/brand/requests')
      } else {
        const u = find(db, body.creatorId) || fail(400, 'Invalid creatorId')
        if (latest(db, me.id, u.id) === 'pending') fail(400, 'A pending request to this creator already exists.')
        Object.assign(r, { by: 'BRAND', brandId: me.id, creatorId: u.id, message: body.description })
        notify(db, u.id, 'request', me.companyName + ' sent you a collaboration request', '/influencer/requests')
      }
      db.requests.unshift(r); return r
    }],
    ['put', /^\/requests\/(\d+)\/status$/, ({ db, me, id, body, fail }) => {
      const r = db.requests.find(x => x.id === Number(id) && [x.brandId, x.creatorId].includes(me.id)) || fail(404, 'Request not found')
      r.status = body.status.toLowerCase()
      const toBrand = me.id === r.creatorId
      notify(db, toBrand ? r.brandId : r.creatorId, 'request', (toBrand ? me.name : me.companyName) + ' has ' + r.status + ' your request', toBrand ? '/brand/requests' : '/influencer/campaigns/' + r.campaignId)
      return r
    }],
    ['get', /^\/influencer\/profile$/, ({ me }) => toProfile(me)],
    ['put', /^\/influencer\/profile$/, ({ me, body }) => { const { id, role, email, ...rest } = body; return toProfile(Object.assign(me, rest)) }],
    ['post', /^\/influencer\/portfolio$/, ({ me, body }) => { me.portfolio.push(body.image); return { portfolio: me.portfolio } }],
    ['delete', /^\/influencer\/portfolio\/(\d+)$/, ({ me, id }) => { me.portfolio.splice(Number(id), 1); return { portfolio: me.portfolio } }],
    ['get', /^\/conversations$/, ({ db, me }) => db.conversations.filter(c => c.users.includes(me.id)).map(c => { const o = find(db, c.users.find(x => x !== me.id)), l = c.messages[c.messages.length - 1]; return { id: c.id, name: o.companyName || o.name, role: o.role, lastMessage: l?.text, lastTime: l ? new Date(l.time).toLocaleDateString('en-IN', { day: 'numeric', month: 'short' }) : '', unread: 0 } })],
    ['post', /^\/conversations$/, ({ db, me, body, fail }) => {
      const o = find(db, body.otherUserId) || fail(404, 'User not found')
      if (latest(db, me.role === 'brand' ? me.id : o.id, me.role === 'brand' ? o.id : me.id) !== 'accepted') fail(403, 'Messaging opens after a request is accepted.')
      let c = db.conversations.find(x => x.users.includes(me.id) && x.users.includes(o.id))
      if (!c) { c = { id: newId(db), users: [me.id, o.id], messages: [] }; db.conversations.push(c) }
      return c
    }],
    ['get', /^\/conversations\/(\d+)\/messages$/, c => chat(c).messages.map(m => ({ ...m, sender: m.from === c.me.id ? 'me' : 'other' }))],
    ['post', /^\/conversations\/(\d+)\/messages$/, c => { const t = chat(c), m = { id: newId(c.db), from: c.me.id, text: c.body.text, time: new Date() }; t.messages.push(m); notify(c.db, t.users.find(x => x !== c.me.id), 'message', 'New message from ' + (c.me.companyName || c.me.name), '/messages'); return m }],
    ['get', /^\/notifications$/, ({ db, me, query }) => db.notifications.filter(x => x.to === me.id && (!query.type || x.type === query.type.replace(/s$/, '')))],
    ['put', /^\/notifications\/read-all$/, ({ db, me }) => { db.notifications.forEach(x => { if (x.to === me.id) x.read = true }) }],
    ['put', /^\/settings\/profile$/, ({ me, body }) => { const { id, role, email, ...rest } = body; return Object.assign(me, rest) }],
    ['put', /^\/settings\/(?:password|notifications)$/, () => ({})],
    ['delete', /^\/settings\/account$/, ({ db, me }) => { db.users = db.users.filter(u => u !== me) }],
  ],
})
