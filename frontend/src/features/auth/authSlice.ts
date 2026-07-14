import { createSlice, PayloadAction } from "@reduxjs/toolkit";
export interface User { id:string; email:string; username:string; roles:string[] }
interface State { access:string|null; refresh:string|null; user:User|null }
const initialState:State={access:sessionStorage.getItem("access"),refresh:sessionStorage.getItem("refresh"),user:null};
const slice=createSlice({name:"auth",initialState,reducers:{authenticated:(state,action:PayloadAction<{access:string;refresh:string;user:User}>)=>{Object.assign(state,action.payload);sessionStorage.setItem("access",action.payload.access);sessionStorage.setItem("refresh",action.payload.refresh)},logout:(state)=>{state.access=null;state.refresh=null;state.user=null;sessionStorage.clear()}}}); export const {authenticated,logout}=slice.actions; export default slice.reducer;
