/** A device input event. */
type BusyInputEvent =
  | { readonly key: 'encoder'; readonly action: 'clockwise' | 'counterclockwise'; readonly delta: 1 | -1 }
  | { readonly key: 'ok' | 'start' | 'back'; readonly action: 'press' | 'release' | 'short' | 'long' | 'repeat' }

/** Subscribes to device input and returns what detaches the handler. The bar may stop an app that nothing keeps alive. */
declare function listen(type: 'input', handler: (event: BusyInputEvent) => void): () => void
