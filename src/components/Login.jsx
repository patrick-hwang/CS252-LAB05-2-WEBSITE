import { useState } from "react";
import { signInWithPopup, signInWithRedirect, signOut } from "firebase/auth";
import { auth, provider } from "../firebaseConfig";

export default function Login() {
  const [user, setUser] = useState(null);
  const [error, setError] = useState(null);

  const handleGoogleSignIn = async () => {
    try {
      // Try popup first
      const result = await signInWithPopup(auth, provider);
      setUser(result.user);
      setError(null);
      
      // Send ID token to backend (optional)
      const idToken = await result.user.getIdToken();
      sendTokenToBackend(idToken);
    } catch (err) {
      // If popup blocked, fallback to redirect
      if (err.code === 'auth/popup-blocked' || err.code === 'auth/popup-closed-by-user') {
        try {
          await signInWithRedirect(auth, provider);
        } catch (redirectErr) {
          setError(`Google Sign-In failed (Redirect): ${redirectErr.message}`);
          console.error("Redirect sign-in error:", redirectErr.code, redirectErr.message);
        }
      } else {
        setError(`Google Sign-In failed: ${err.message}`);
        console.error("Popup sign-in error:", err.code, err.message);
      }
    }
  };

  const sendTokenToBackend = async (idToken) => {
    try {
      const response = await fetch("/api/login-google", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ idToken })
      });
      const data = await response.json();
      if (response.ok) {
        console.log("Backend verification successful:", data);
      } else {
        console.warn("Backend verification failed:", data.error || data.message);
      }
    } catch (err) {
      console.error("Error sending token to backend:", err);
    }
  };

  const handleGoogleSignOut = async () => {
    try {
      await signOut(auth);
      setUser(null);
      setError(null);
    } catch (err) {
      setError(`Sign-out failed: ${err.message}`);
    }
  };

  return (
    <div className="auth-container">
      <div className="auth-box">
        {!user ? (
          <div>
            <button onClick={handleGoogleSignIn} className="google-signin-btn">
              🔐 Sign in with Google
            </button>
            {error && <p className="error-message">{error}</p>}
          </div>
        ) : (
          <div className="user-info">
            <img src={user.photoURL} alt="User avatar" className="user-avatar" />
            <div>
              <p className="user-name">{user.displayName}</p>
              <p className="user-email">{user.email}</p>
              <button onClick={handleGoogleSignOut} className="signout-btn">
                Sign Out
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
