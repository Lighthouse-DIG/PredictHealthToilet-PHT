from statemachine import StateMachine, State

import schemas.dehydration_state as dhs
import digital_twin.state_machine.rules as rules


class HidratacionSM(StateMachine):
    # States
    E0 = State("E0", value=dhs.States.E0, initial=True)
    E1 = State("E1", value=dhs.States.E1)
    E2 = State("E2", value=dhs.States.E2)
    E3 = State("E3", value=dhs.States.E3)
    E4 = State("E4", value=dhs.States.E4)

    # Single event: evaluate
    # WARNING: The order of the transitions matters! More specific conditions should 
    #          be defined before more general ones to ensure correct behavior.
    #          In our case, more severe states (E3) should be checked before less severe ones (E1, E2), 
    #          and recovery (E4) should be checked last.

    E0_E3 = E0.to(E3, event="evaluate", cond="c_E0_E3")
    E0_E2 = E0.to(E2, event="evaluate", cond="c_E0_E2")
    E0_E1 = E0.to(E1, event="evaluate", cond="c_E0_E1")

    E1_E3 = E1.to(E3, event="evaluate", cond="c_E1_E3")
    E1_E2 = E1.to(E2, event="evaluate", cond="c_E1_E2")
    E1_E0 = E1.to(E0, event="evaluate", cond="c_E1_E0")

    E2_E3 = E2.to(E3, event="evaluate", cond="c_E2_E3")
    E2_E4 = E2.to(E4, event="evaluate", cond="c_E2_E4")

    E3_E4 = E3.to(E4, event="evaluate", cond="c_E3_E4")

    E4_E3 = E4.to(E3, event="evaluate", cond="c_E4_E3")
    E4_E2 = E4.to(E2, event="evaluate", cond="c_E4_E2")
    E4_E1 = E4.to(E1, event="evaluate", cond="c_E4_E1")
    E4_E0 = E4.to(E0, event="evaluate", cond="c_E4_E0")

    # Fallback transitions to stay in the same state when no rule matches.
    # Must be defined after specific transitions so they only trigger last.
    E0_E0 = E0.to(E0, event="evaluate", cond="c_stay")
    E1_E1 = E1.to(E1, event="evaluate", cond="c_stay")
    E2_E2 = E2.to(E2, event="evaluate", cond="c_stay")
    E3_E3 = E3.to(E3, event="evaluate", cond="c_stay")
    E4_E4 = E4.to(E4, event="evaluate", cond="c_stay")
    
    
    # Guards
    def c_E0_E1(self, var, thr):
        return rules.E0_E1(var, thr)
    
    def c_E0_E2(self, var, thr):
        return rules.E0_E2(var, thr)

    def c_E0_E3(self, var, thr):
        return rules.E0_E3(var, thr)

    def c_E1_E0(self, var, thr):
        return rules.E1_E0(var, thr)

    def c_E1_E2(self, var, thr):
        return rules.E1_E2(var, thr)

    def c_E1_E3(self, var, thr):
        return rules.E1_E3(var, thr)

    def c_E2_E4(self, var, thr):
        return rules.E2_E4(var, thr)

    def c_E2_E3(self, var, thr):
        return rules.E2_E3(var, thr)

    def c_E3_E4(self, var, thr):
        return rules.E3_E4(var, thr)

    def c_E4_E0(self, var, thr):
        return rules.E4_E0(var, thr)

    def c_E4_E1(self, var, thr):
        return rules.E4_E1(var, thr)

    def c_E4_E3(self, var, thr):
        return rules.E4_E3(var, thr)

    def c_E4_E2(self, var, thr):
        return rules.E4_E2(var, thr)

    def c_stay(self, var, thr):
        print("Fallback transition triggered -> State is not changed")
        return True
