import { startDemo } from './demo-common.js'

let n = 0
const PLAN = [
  ['Milestone 1: Literature Review', [['Collect papers', ['Search for keywords', 'Save PDFs']], ['Review papers', ['Summarise key findings', 'Identify the research gap']]]],
  ['Milestone 2: Experiment Design', [['Hypothesis', ['Brainstorm ideas', 'Write testable hypotheses']], ['Method', ['Choose a dataset', 'Plan the evaluation']]]],
  ['Milestone 3: Thesis Writing', [['Draft', ['Write the introduction', 'Write the results']]]],
]
const makeProgress = (studentId, done, days = 1) => {
  let left = done
  const node = (title, extra) => ({ _id: 'n' + ++n + '-' + studentId, title, description: '', status: 'Locked', ...extra })
  const milestones = PLAN.map(([t, stages]) => node(t, { stages: stages.map(([s, subs]) => node(s, { tasks: [node(s + ' tasks', { subtasks: subs.map(x => node(x, { status: left-- > 0 ? 'Completed' : 'Locked' })) })] })) }))
  propagate(milestones)
  return { studentId, milestones, audit: done ? [{ when: new Date(Date.now() - days * 864e5) }] : [] }
}
const parent = c => c.every(x => x.status === 'Completed') ? 'Completed' : c.some(x => x.status !== 'Locked') ? 'In Progress' : 'Locked'
function propagate(ms) { ms.forEach(m => { m.stages.forEach(s => { s.tasks.forEach(t => { t.status = parent(t.subtasks) }); s.status = parent(s.tasks) }); m.status = parent(m.stages) }) }
function setStatus(inst, id, status, by) {
  const walk = list => list.some(x => { if (x._id === id) { x.status = status; return true } return walk(x.stages || x.tasks || x.subtasks || []) })
  if (!walk(inst.milestones)) return false
  propagate(inst.milestones); inst.audit.push({ when: new Date(), by, newStatus: status }); return true
}
const user = (id, name, email, role, program) => ({ id, _id: id, name, email, role, program, memberSince: '2025-08-01', lastLogin: new Date(), personalInfo: {}, academicInfo: {}, facultyInfo: {}, researchProfile: { researchProgress: 0 } })
const session = u => ({ token: 'demo-' + u.id, user: { id: u.id, name: u.name, email: u.email, role: u.role } })
const mine = ({ db, me, fail }) => db.progress.find(p => p.studentId === me.id) || fail(404, { message: 'No progress found' })
const update = field => ({ me, body }) => { Object.assign(field ? me[field] : me, body); return { success: true, message: 'Updated', data: me } }

startDemo({
  key: 'researchnest',
  roles: [['View as student', 'u1'], ['View as faculty', 'u0']],
  home: () => '#/dashboard',
  seed: () => ({
    users: [user('u0', 'Dr. Sample Faculty', 'faculty@example.com', 'Faculty'), user('u1', 'Asha Sample', 'student@example.com', 'Student', 'M.Tech'), user('u2', 'Ravi Sample', 'ravi@example.com', 'Student', 'PhD'), user('u3', 'Meera Sample', 'meera@example.com', 'Student', 'MS by Research'), user('u4', 'Kabir Sample', 'kabir@example.com', 'Student', 'PhD')],
    progress: [makeProgress('u1', 5, 1), makeProgress('u2', 9, 2), makeProgress('u3', 3, 6), makeProgress('u4', 1, 12)],
  }),
  routes: [
    ['post', /^\/auth\/login$/, ({ db, body, fail }) => session(db.users.find(u => u.email === body.email) || fail(400, { message: 'Invalid credentials' })), true],
    ['post', /^\/auth\/register$/, ({ db, body, fail }) => {
      if (db.users.some(u => u.email === body.email)) fail(400, { message: 'Email exists' })
      const u = user('u' + Date.now(), body.name, body.email, body.role, 'New student'); db.users.push(u)
      if (u.role === 'Student') db.progress.push(makeProgress(u.id, 0))
      return session(u)
    }, true],
    ['get', /^\/progress\/me$/, mine],
    ['patch', /^\/progress\/node\/([^/]+)$/, c => { const p = mine(c); if (!setStatus(p, c.id, c.body.status, c.me.id)) c.fail(404, { message: 'Node not found' }); return p }],
    ['post', /^\/progress\/([^/]+)\/node\/([^/]+)\/override$/, ({ db, me, id, id2, body, fail }) => {
      if (me.role !== 'Faculty') fail(403, { message: 'Forbidden' })
      const p = db.progress.find(x => x.studentId === id) || fail(404, { message: 'No progress found' })
      if (!setStatus(p, id2, body.status, me.id)) fail(404, { message: 'Node not found' })
      return p
    }],
    ['get', /^\/faculty\/my-students$/, ({ db, me, fail }) => me.role !== 'Faculty' ? fail(403, { message: 'Forbidden' }) : db.users.filter(u => u.role === 'Student').map(u => ({ ...u, progress: db.progress.find(p => p.studentId === u.id) || null }))],
    ['get', /^\/profile\/my-profile$/, ({ db, me }) => {
      const subs = (db.progress.find(p => p.studentId === me.id)?.milestones || []).flatMap(m => m.stages.flatMap(s => s.tasks.flatMap(t => t.subtasks)))
      const pct = subs.length ? Math.round(100 * subs.filter(s => s.status === 'Completed').length / subs.length) : 0
      return { success: true, data: { ...me, userId: me.id, researchProfile: { ...me.researchProfile, researchProgress: pct } } }
    }],
    ['put', /^\/profile\/personal-info$/, update('personalInfo')],
    ['put', /^\/profile\/academic-info$/, update('academicInfo')],
    ['put', /^\/profile\/faculty-info$/, update('facultyInfo')],
    ['put', /^\/profile\/research-info$/, update('researchProfile')],
    ['put', /^\/profile\/change-password$/, () => ({ success: true, message: 'Password updated successfully' })],
  ],
})
