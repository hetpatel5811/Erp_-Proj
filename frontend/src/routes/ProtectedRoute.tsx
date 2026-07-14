import { Navigate, Outlet } from "react-router-dom"; import { useSelector } from "react-redux"; import { RootState } from "../app/store";
export function ProtectedRoute(){return useSelector((s:RootState)=>s.auth.access)?<Outlet/>:<Navigate to="/login" replace/>}
