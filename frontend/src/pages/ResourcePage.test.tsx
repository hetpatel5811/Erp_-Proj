import "@testing-library/jest-dom"; import { render, screen } from "@testing-library/react"; import { QueryClient, QueryClientProvider } from "@tanstack/react-query"; import { ResourcePage } from "./ResourcePage";
vi.mock("../services/api",()=>({api:{get:()=>Promise.resolve({data:{results:[]}})}}));
test("renders resource title",async()=>{render(<QueryClientProvider client={new QueryClient()}><ResourcePage title="Students" resource="students"/></QueryClientProvider>);expect(await screen.findByText("Students")).toBeInTheDocument()});
