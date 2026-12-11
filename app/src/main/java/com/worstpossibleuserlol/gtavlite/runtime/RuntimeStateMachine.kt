package com.worstpossibleuserlol.gtavlite.runtime

import java.util.concurrent.atomic.AtomicReference

enum class RuntimeState {
    UNAVAILABLE,
    CHECKING,
    READY,
    STARTING,
    RUNNING,
    STOPPING,
    FAILED,
}

/**
 * Small thread-safe lifecycle gate for a future runtime adapter.
 * This class does not launch or emulate a game engine.
 */
class RuntimeStateMachine(initial: RuntimeState = RuntimeState.UNAVAILABLE) {
    private val state = AtomicReference(initial)

    fun current(): RuntimeState = state.get()

    fun transition(next: RuntimeState): Boolean {
        while (true) {
            val previous = state.get()
            if (next !in allowedTransitions(previous)) return false
            if (state.compareAndSet(previous, next)) return true
        }
    }

    private fun allowedTransitions(from: RuntimeState): Set<RuntimeState> = when (from) {
        RuntimeState.UNAVAILABLE -> setOf(RuntimeState.CHECKING)
        RuntimeState.CHECKING -> setOf(RuntimeState.READY, RuntimeState.UNAVAILABLE, RuntimeState.FAILED)
        RuntimeState.READY -> setOf(RuntimeState.STARTING, RuntimeState.CHECKING, RuntimeState.UNAVAILABLE)
        RuntimeState.STARTING -> setOf(RuntimeState.RUNNING, RuntimeState.FAILED, RuntimeState.STOPPING)
        RuntimeState.RUNNING -> setOf(RuntimeState.STOPPING, RuntimeState.FAILED)
        RuntimeState.STOPPING -> setOf(RuntimeState.READY, RuntimeState.UNAVAILABLE, RuntimeState.FAILED)
        RuntimeState.FAILED -> setOf(RuntimeState.CHECKING, RuntimeState.UNAVAILABLE)
    }
}
