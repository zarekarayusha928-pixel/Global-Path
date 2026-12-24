import { BrowserRouter, Route, Routes } from 'react-router-dom';
import { ToastProvider } from './components/ui';
import { DesignSystemPage } from './pages/DesignSystemPage';
import { FoundationHomePage } from './pages/FoundationHomePage';
import { ModuleNotImplementedPage } from './pages/ModuleNotImplementedPage';

export function App() {
  return (
    <ToastProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<FoundationHomePage />} />
          <Route path="/design-system" element={<DesignSystemPage />} />

          {/* Transparent unbuilt-module routes — zero fake features or dead links */}
          <Route
            path="/dashboard"
            element={
              <ModuleNotImplementedPage
                title="Student dashboard"
                plannedPhase="Phase 7+ (Auth & Profile)"
                description="Overview answering where you are in the process and what to do next."
                layout="dashboard"
              />
            }
          />
          <Route
            path="/universities"
            element={
              <ModuleNotImplementedPage
                title="Explore universities"
                plannedPhase="Phase 9"
                description="Search, filter, save, and compare sourced universities and courses."
                layout="public"
              />
            }
          />
          <Route
            path="/scholarships"
            element={
              <ModuleNotImplementedPage
                title="Scholarships"
                plannedPhase="Phase 10"
                description="Potential scholarship matches with clear eligibility explanations and official links."
                layout="public"
              />
            }
          />
          <Route
            path="/exams"
            element={
              <ModuleNotImplementedPage
                title="Exam guide"
                plannedPhase="Phase 11"
                description="IELTS, TOEFL, PTE, Duolingo, GRE, GMAT, and SAT official requirements and guides."
                layout="public"
              />
            }
          />
          <Route
            path="/finance"
            element={
              <ModuleNotImplementedPage
                title="Financial planner"
                plannedPhase="Phase 12"
                description="Official proof-of-funds rules separated from editable personal cost estimates."
                layout="dashboard"
              />
            }
          />
          <Route
            path="/reality-check"
            element={
              <ModuleNotImplementedPage
                title="Student Reality Checker"
                plannedPhase="Phase 12+"
                description="Deterministic 5-pillar feasibility check without guarantees or fake probabilities."
                layout="dashboard"
              />
            }
          />
          <Route
            path="/applications"
            element={
              <ModuleNotImplementedPage
                title="Applications & documents"
                plannedPhase="Phase 13"
                description="Per-university checklists, SOP/LOR tracking, deadlines, and private document vault."
                layout="dashboard"
              />
            }
          />
          <Route
            path="/visa"
            element={
              <ModuleNotImplementedPage
                title="Visa assistant"
                plannedPhase="Phase 14"
                description="Country-specific official immigration checklists and timelines (no outcome predictions)."
                layout="dashboard"
              />
            }
          />
          <Route
            path="/community"
            element={
              <ModuleNotImplementedPage
                title="Student community"
                plannedPhase="Phase 15"
                description="Verified peer mentorship with opt-in privacy controls and student-experience labels."
                layout="public"
              />
            }
          />
          <Route
            path="/assistant"
            element={
              <ModuleNotImplementedPage
                title="AI assistant"
                plannedPhase="Phase 16"
                description="Source-grounded chat with citations and explicit uncertainty fallback."
                layout="dashboard"
              />
            }
          />
          <Route
            path="/profile"
            element={
              <ModuleNotImplementedPage
                title="Profile & privacy"
                plannedPhase="Phase 7"
                description="Academic background, goals, budget preferences, and private-by-default settings."
                layout="dashboard"
              />
            }
          />
          <Route
            path="/how-it-works"
            element={
              <ModuleNotImplementedPage
                title="How it works"
                plannedPhase="Phase 6"
                description="Step-by-step overview of GlobalPath's free, source-cited planning workflow."
                layout="public"
              />
            }
          />
          <Route
            path="/sign-in"
            element={
              <ModuleNotImplementedPage
                title="Sign in"
                plannedPhase="Phase 7"
                description="Secure authentication with email verification and cookie/CSRF protection."
                layout="public"
              />
            }
          />
          <Route
            path="/sign-up"
            element={
              <ModuleNotImplementedPage
                title="Create free account"
                plannedPhase="Phase 7"
                description="Free student registration with age gate and skippable onboarding."
                layout="public"
              />
            }
          />
          <Route
            path="/privacy"
            element={
              <ModuleNotImplementedPage
                title="Privacy policy"
                plannedPhase="Phase 6 (Legal review required)"
                description="Plain-language privacy notice aligned with India DPDP Act 2023."
                layout="public"
              />
            }
          />
          <Route
            path="/terms"
            element={
              <ModuleNotImplementedPage
                title="Terms of use"
                plannedPhase="Phase 6 (Legal review required)"
                description="Terms covering informational guidance and non-guarantee boundaries."
                layout="public"
              />
            }
          />
          <Route
            path="/sources-policy"
            element={
              <ModuleNotImplementedPage
                title="Source verification policy"
                plannedPhase="Phase 6 / Phase 8"
                description="How GlobalPath labels official sources, verified facts, estimates, and peer posts."
                layout="public"
              />
            }
          />
          <Route path="*" element={<FoundationHomePage />} />
        </Routes>
      </BrowserRouter>
    </ToastProvider>
  );
}
export default App;
