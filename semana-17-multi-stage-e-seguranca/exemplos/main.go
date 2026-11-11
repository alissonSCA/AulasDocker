package main

import (
	"fmt"
	"net/http"
	"os"
)

func handler(w http.ResponseWriter, r *http.Request) {
	hostname, _ := os.Hostname()
	fmt.Fprintf(w, "🚀 Servidor Go compilado com Multi-stage Build!\n")
	fmt.Fprintf(w, "Container ID / Hostname: %s\n", hostname)
	fmt.Fprintf(w, "Ambiente: Produção Segura (Non-root)\n")
}

func main() {
	port := os.Getenv("PORT")
	if port == "" {
		port = "8080"
	}
	http.HandleFunc("/", handler)
	fmt.Printf("Servidor escutando na porta %s...\n", port)
	if err := http.ListenAndServe(":"+port, nil); err != nil {
		fmt.Printf("Erro ao iniciar servidor: %v\n", err)
	}
}
