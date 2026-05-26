import { createTheme } from "@mui/material/styles";

const theme = createTheme({
  palette: {
    mode: "dark",

    primary: {
      main: "#2e7d32",
    },

    secondary: {
      main: "#ffb300",
    },

    background: {
      default: "#121212",
      paper: "#1e1e1e",
    },
  },

  typography: {
    fontFamily: "Roboto, sans-serif",
  },

  shape: {
    borderRadius: 12,
  },
});

export default theme;