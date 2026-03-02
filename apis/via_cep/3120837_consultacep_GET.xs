query consultacep verb=GET {
  api_group = "ViaCEP"

  input {
    text cep? filters=trim
  }

  stack {
    var $url {
      value = '"https://viacep.com.br/ws/" ~$input.cep ~ \"/json\"'
    }
  
    api.request {
      url = $url
      method = "GET"
      headers = ["Content-Type: application/json"]
    } as $api1
  
    var $x1 {
      value = "{      status: $var.api1.response.status,     endereco: $var.api1.response.result }"
    }
  
    var $erro {
      value = true
    }
  
    try_catch {
      try {
        var $erro {
          value = $x1.endereco.erro
        }
      }
    
      catch {
        var $erro {
          value = false
        }
      }
    }
  
    conditional {
      if ($x1.status == 400 || $erro) {
        var $resp {
          value = '{"status": true, "endereco": $x1.endereco}'
        }
      }
    
      else {
        var $resp {
          value = ' {"status": true, "endereco": $x1.endereco}'
        }
      }
    }
  }

  response = {result1: $url, resp: $resp}
}