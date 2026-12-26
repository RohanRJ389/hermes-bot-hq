import assert from 'node:assert/strict'
import test from 'node:test'

import { loadPlugin } from './load-plugin.mjs'

// Drawn faces blink on one shared clock. The clock is the SDK's; these tests
// drive it by hand.

function fakeFace() {
  const nodes = { '[data-eyes-open]': {}, '[data-eyes-shut]': {} }

  for (const node of Object.values(nodes)) {
    node.setAttribute = (name, value) => (node[name] = value)
  }

  return {
    querySelector: selector => nodes[selector],
    eyes: () => [nodes['[data-eyes-open]'].opacity, nodes['[data-eyes-shut]'].opacity]
  }
}

function fakeSdk() {
  const loops = []

  return {
    loops,
    createBudgetedLoop: (draw, options) => {
      const loop = { draw, options, wakes: 0, disposed: false }

      loop.wake = () => (loop.wakes += 1)
      loop.dispose = () => (loop.disposed = true)
      loops.push(loop)

      return loop
    }
  }
}

const OPEN = ['1', '0']
const SHUT = ['0', '1']

test('eyes shut for the last 0.18s of every 3.2s, like the bot list', () => {
  const { eyesShutAt } = loadPlugin()

  assert.deepEqual([0, 3, 3.1, 3.19, 3.25, 6.3].map(eyesShutAt), [false, false, true, true, false, true])
})

test('every mounted face blinks together on one clock', () => {
  const sdk = fakeSdk()
  const { trackBlink } = loadPlugin({ sdk })
  const faces = [fakeFace(), fakeFace()]

  faces.forEach(trackBlink)
  assert.equal(sdk.loops.length, 1)

  sdk.loops[0].draw(3100)
  assert.deepEqual(faces.map(face => face.eyes()), [SHUT, SHUT])

  sdk.loops[0].draw(3300)
  assert.deepEqual(faces.map(face => face.eyes()), [OPEN, OPEN])
})

test('the clock parks with no faces mounted and wakes for the next one', () => {
  const sdk = fakeSdk()
  const { trackBlink } = loadPlugin({ sdk })
  const untrack = trackBlink(fakeFace())
  const [loop] = sdk.loops

  assert.equal(loop.options.idleWhen(), false)
  untrack()
  assert.equal(loop.options.idleWhen(), true)

  trackBlink(fakeFace())
  assert.equal(loop.wakes, 1)
  assert.equal(sdk.loops.length, 1)
})

test('reduced motion keeps the eyes open', t => {
  globalThis.matchMedia = () => ({ matches: true })
  t.after(() => delete globalThis.matchMedia)

  const sdk = fakeSdk()
  const { trackBlink } = loadPlugin({ sdk })
  const face = fakeFace()

  trackBlink(face)
  sdk.loops[0].draw(3100)
  assert.deepEqual(face.eyes(), OPEN)
})

test('an older desktop without the loop helper still draws a face', () => {
  const { ShapeFace, trackBlink } = loadPlugin()

  assert.equal(ShapeFace({ shape: 'circle', color: '#fff' }).type, 'svg')
  assert.equal(trackBlink(fakeFace()), undefined)
})

test('unloading the plugin stops the clock with the eyes open', () => {
  const sdk = fakeSdk()
  const { disposers, trackBlink } = loadPlugin({ sdk })
  const face = fakeFace()

  trackBlink(face)
  sdk.loops[0].draw(3100)
  disposers.forEach(dispose => dispose())

  assert.equal(sdk.loops[0].disposed, true)
  assert.deepEqual(face.eyes(), OPEN)
})
