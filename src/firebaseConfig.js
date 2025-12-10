import { initializeApp } from "firebase/app";
import { getAuth, GoogleAuthProvider } from "firebase/auth";

const firebaseConfig = {
  apiKey: "AIzaSyCsAOO-b3FuTlmIc4iUEvkn5zid6KoweaE",
  authDomain: "the-4d-map.firebaseapp.com",
  projectId: "the-4d-map",
  storageBucket: "the-4d-map.firebasestorage.app",
  messagingSenderId: "118252412660",
  appId: "1:118252412660:web:01793a6a6eaaf5e3a148a1",
  measurementId: "G-TWFNB81ZME"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export const provider = new GoogleAuthProvider();
